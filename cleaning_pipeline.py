
import pandas as pd
import numpy as np


def clean_agent_data(txns, agents):
    """
    Audit and clean mobile-money agent transaction data.

    Parameters
    ----------
    txns : pandas.DataFrame
        Transaction records containing:
        txn_id, agent_id, txn_type, amount, txn_date.

    agents : pandas.DataFrame
        Agent register containing:
        agent_id, county, onboarded.

    Returns
    -------
    clean_df : pandas.DataFrame
        Cleaned transactions enriched with agent information.

    log : pandas.DataFrame
        Record of detected data quality issues and actions taken.
    """

    clean_df = txns.copy()
    agents_df = agents.copy()

    log_entries = []

    def add_log(issue, dimension, column, rows_affected, action):
        log_entries.append({
            "issue": issue,
            "dimension": dimension,
            "column": column,
            "rows_affected": int(rows_affected),
            "action": action
        })

   
    # 1. STANDARDISE COLUMN WHITESPACE
    clean_df.columns = clean_df.columns.str.strip()
    agents_df.columns = agents_df.columns.str.strip()

   
    # 2. IDENTIFY AND REMOVE DUPLICATE TRANSACTIONS
    duplicate_mask = clean_df.duplicated(
        subset=["txn_id"], keep="first"
    )

    duplicate_count = duplicate_mask.sum()

    add_log(
        "Duplicate transaction IDs", "Uniqueness", "txn_id",
        duplicate_count, "Removed duplicates and retained the first occurrence"
    )
    clean_df = clean_df.loc[~duplicate_mask].copy()

   
    # 3. STANDARDISE TRANSACTION TYPES
    original_types = clean_df["txn_type"].copy()

    clean_df["txn_type"] = (
        clean_df["txn_type"]
        .astype("string")
        .str.strip()
        .str.lower()
        .map({
            "deposit": "Deposit", "withdrawal": "Withdrawal"
        })
    )

    changed_types = (
        original_types.fillna("").astype(str) != clean_df["txn_type"].fillna("").astype(str)
    )

    add_log(
        "Transaction type standardisation", "Consistency", "txn_type",
        changed_types.sum(),
        "Standardised values to Deposit and Withdrawal"
    )
    invalid_types = clean_df["txn_type"].isna().sum()

    add_log(
        "Missing or invalid transaction types", "Validity", "txn_type",
        invalid_types,
        "Retained as missing for review"
    )


    # 4. CONVERT AMOUNTS TO NUMERIC
    original_amount = clean_df["amount"].copy()

    numeric_amount = pd.to_numeric(
        original_amount,
        errors="coerce"
    )

    missing_or_invalid_amounts = numeric_amount.isna().sum()

    add_log(
        "Missing or invalid transaction amounts", "Completeness", "amount",
        missing_or_invalid_amounts,
        "Imputed using the median of valid transaction amounts"
    )

    
    # 5. FLAG OUTLIERS BEFORE IMPUTATION
    valid_amounts = numeric_amount.dropna()

    if len(valid_amounts) > 0:
        q1 = valid_amounts.quantile(0.25)
        q3 = valid_amounts.quantile(0.75)

        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        clean_df["is_outlier"] = (
            numeric_amount.lt(lower_bound)
            | numeric_amount.gt(upper_bound)
        ).fillna(False)

    else:
        clean_df["is_outlier"] = False

    outlier_count = clean_df["is_outlier"].sum()

    add_log(
        "Potential amount outliers",
        "Accuracy",
        "amount",
        outlier_count,
        "Flagged using the 1.5 x IQR rule; values retained"
    )

 
    # 6. IMPUTE MISSING OR INVALID AMOUNTS
    clean_df["amount_imputed"] = numeric_amount.isna()

    if numeric_amount.notna().any():
        median_amount = numeric_amount.median()

        clean_df["amount"] = numeric_amount.fillna(
            median_amount
        )

        add_log(
            "Amount imputation",
            "Completeness",
            "amount",
            missing_or_invalid_amounts,
            f"Replaced missing values with median {median_amount:.2f}"
        )

    else:
        clean_df["amount"] = numeric_amount

    
    # 7. CONVERT TRANSACTION DATES
    original_dates = clean_df["txn_date"].copy()

    normalised_dates = (
        original_dates
        .astype("string")
        .str.strip()
        .str.replace("/", "-", regex=False)
    )

    clean_df["txn_date"] = pd.to_datetime(
        normalised_dates,
        format="mixed",
        errors="coerce"
    )

    invalid_dates = clean_df["txn_date"].isna().sum()
    add_log(
        "Invalid or unparseable transaction dates", "Validity", "txn_date",
        invalid_dates,
        "Converted valid dates to datetime; invalid dates retained as NaT"
    )

   
    # 8. MATCH TRANSACTIONS TO THE AGENT REGISTER
    agents_df["agent_id"] = (
        agents_df["agent_id"].astype("string").str.strip()
    )

    clean_df["agent_id"] = (
        clean_df["agent_id"].astype("string").str.strip()
    )

    # Avoid duplicate agent IDs multiplying transaction rows.
    agents_df = agents_df.drop_duplicates(
        subset=["agent_id"],
        keep="first"
    )

    clean_df = clean_df.merge(
        agents_df,
        on="agent_id",
        how="left",
        indicator=True,
        validate="many_to_one"
    )

    unknown_agent_mask = clean_df["_merge"].eq("left_only")
    unknown_agent_count = unknown_agent_mask.sum()

    add_log(
        "Transactions with unknown agent IDs",
        "Validity",
        "agent_id",
        unknown_agent_count,
        "Retained transactions and assigned county as Unknown"
    )
    clean_df["county"] = clean_df["county"].fillna("Unknown")
    clean_df.drop(columns=["_merge"], inplace=True)

    
    # 9. FINAL DATA TYPES AND COLUMN ORDER
    clean_df["amount"] = pd.to_numeric(
        clean_df["amount"],
        errors="coerce"
    )

    clean_df["amount_imputed"] = (
        clean_df["amount_imputed"].astype(bool)
    )

    clean_df["is_outlier"] = (
        clean_df["is_outlier"].astype(bool)
    )

    log = pd.DataFrame(
        log_entries,
        columns=[
            "issue", "dimension", "column", "rows_affected", "action"
        ]
    )
    return clean_df, log
