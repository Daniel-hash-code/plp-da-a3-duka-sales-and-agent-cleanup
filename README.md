# Duka Sales Exploration and Mobile Money Agent Network Clean-Up

**Name:** Daniel Kinyanjui NJenga

**Cohort:** 1 Million Devs Cohort

## Project Overview

This project focuses on two data analytics engagements using Python, Pandas, NumPy and Microsoft Excel.

The first engagement explores sales data from Duka Electronics to identify revenue patterns, branch performance, product performance and customer purchasing trends.

The second engagement audits and cleans mobile money agent transaction data, addressing duplicate records, inconsistent transaction types, missing amounts, potential outliers and unmatched agent records.

The project demonstrates practical data analytics skills, including data generation, exploratory data analysis, data cleaning, data transformation, Excel analysis, reusable Python functions and data quality reporting.

## Project Objectives

- Generate reproducible datasets for analysis.
- Explore sales performance across branches, products and sales channels.
- Identify meaningful revenue and transaction patterns.
- Audit and clean mobile money agent transaction records.
- Handle missing values, duplicates, inconsistent categories and potential outliers.
- Integrate transaction records with an agent register.
- Develop a reusable data-cleaning pipeline.
- Communicate findings through notebooks, Excel and CSV outputs.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and cleaning |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations and data generation |
| Jupyter Notebook / Google Colab | Analysis and documentation |
| Microsoft Excel | Spreadsheet analysis, summaries and visualisation |
| Git and GitHub | Version control and project hosting |
| OpenPyXL | Excel workbook support |

## Repository Structure

```text
plp-da-a3-duka-sales-and-agent-cleanup/
│
├── README.md
├── .gitignore
├── requirements.txt
├── generate_data.py
│
├── duka_sales_exploration.ipynb
├── agent_cleanup.ipynb
├── cleaning_pipeline.py
│
├── excel/
│   └── duka_branch_summary.xlsx
│
└── outputs/
    ├── premium_online_coast_capital.csv
    └── agent_transactions_clean.csv
```

**Note:** Raw generated datasets (`duka_sales.csv`, `agents.csv` and `agent_transactions.csv`) are excluded from version control. They can be recreated using `generate_data.py`.

## Engagement 1: Duka Sales Exploration

### Project Description

This engagement explores sales records from Duka Electronics across different branches, products, sales channels and dates.

The analysis focuses on understanding revenue distribution, identifying high-performing branches and products, and investigating purchasing patterns.

### Dataset Overview

- Original records: 1,000 sales transactions.
- Time period: 1 January 2026 – 29 June 2026.
- Branches: Nairobi, Mombasa, Nakuru, Kisumu and Eldoret.
- Products: Laptop, Tablet, Phone, Headphones and Charger.
- Sales channels: In-store, Online and Phone order.

### Key Findings

- Total revenue was **KES 71,792,500**.
- Nairobi was the highest-performing branch, generating **KES 26,106,100**.
- Eldoret recorded the lowest branch revenue at **KES 8,844,200**.
- Laptops generated the highest product revenue at **KES 41,535,000**.
- Tablets recorded the highest unit sales, with 691 units.
- April was the strongest month, generating **KES 13,518,300**.
- Weekend orders had a slightly higher average transaction value than weekday orders.
- Premium online purchases in Nairobi and Mombasa accounted for 83 orders worth **KES 10,218,000**.

### Deliverables

- `duka_sales_exploration.ipynb` – exploratory analysis and visualisations.
- `excel/duka_branch_summary.xlsx` – Excel-based branch analysis and summaries.
- `outputs/premium_online_coast_capital.csv` – filtered premium online sales for Nairobi and Mombasa.

## Engagement 2: Mobile Money Agent Network Clean-Up

### Project Description

This engagement focuses on auditing and cleaning mobile money agent transaction records and integrating them with an agent register.

The cleaning process addresses data quality issues while preserving valid transaction information and maintaining records that cannot be matched to the agent register.

### Data Quality Audit

The original transaction dataset contained **612 records**, including duplicate transaction IDs and records with missing or inconsistent values.

The audit identified:

| Data quality issue | Records identified |
|---|---:|
| Duplicate transaction IDs | 12 |
| Transaction types requiring standardisation | 376 |
| Missing or invalid amounts | 20 |
| Potential amount outliers | 40 |
| Unknown agent records | 7 |

### Cleaning Operations

The cleaning pipeline performs the following operations:

1. Removes duplicate transaction IDs while retaining the first occurrence.
2. Standardises transaction types into `Deposit` and `Withdrawal`.
3. Converts transaction amounts into numeric values.
4. Identifies missing or invalid transaction amounts.
5. Imputes missing amounts using the median.
6. Flags potential outliers using the Interquartile Range (IQR) method.
7. Normalises transaction dates and converts them into datetime values.
8. Merges transactions with the agent register.
9. Retains unmatched agent records and assigns them an `Unknown` county.

### Cleaning Results

| Validation measure | Final result |
|---|---:|
| Original transactions | 612 |
| Cleaned transactions | 600 |
| Duplicate transaction IDs remaining | 0 |
| Missing amounts remaining | 0 |
| Missing dates remaining | 0 |
| Imputed amounts | 20 |
| Flagged potential outliers | 40 |
| Unknown agent transactions retained | 7 |

The median transaction amount used for imputation was **KES 1,776.50**.

Potential outliers were flagged rather than automatically removed because unusually large transactions may represent legitimate business activity and require further investigation.

### County-Level Findings

- Nairobi recorded the highest combined transaction value at **KES 705,626**, across 180 transactions.
- Mombasa recorded the highest withdrawal value at **KES 368,592**.
- Nakuru recorded the highest average withdrawal amount at **KES 8,425.50**.
- Seven transactions could not be matched to the agent register and were retained with an `Unknown` county classification.

### Reusable Cleaning Pipeline

The cleaning logic is implemented in `cleaning_pipeline.py` through the reusable function:

```python
clean_agent_data(txns, agents)
```

The function accepts transaction data and the agent register, then returns the cleaned transaction dataset and a cleaning log.

This separates the cleaning logic from the notebook and makes it reusable in other data-processing workflows.

### Deliverables

- `agent_cleanup.ipynb` – data auditing, cleaning, analysis and reporting.
- `cleaning_pipeline.py` – reusable data-cleaning function.
- `outputs/agent_transactions_clean.csv` – cleaned transaction dataset.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Daniel-hash-code/plp-da-a3-duka-sales-and-agent-cleanup.git
```

### 2. Navigate into the project directory

```bash
cd plp-da-a3-duka-sales-and-agent-cleanup
```

### 3. Create a virtual environment (optional)

```bash
python -m venv .venv
```

On Windows PowerShell, activate it using:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Generate the datasets

Run the data generator from the project root:

```bash
python generate_data.py
```

This recreates the raw datasets required by the analysis notebooks.

### 6. Run the analysis

Open the notebooks using Jupyter Notebook or upload the project to Google Colab:

- `duka_sales_exploration.ipynb`
- `agent_cleanup.ipynb`

Run the notebook cells in sequence.

The agent-cleaning notebook uses `cleaning_pipeline.py` to perform the reusable cleaning operations.

## Data Quality Considerations

The project applies several data quality principles:

- **Completeness:** Identifying and handling missing transaction amounts and other incomplete records.
- **Uniqueness:** Removing duplicate transaction IDs.
- **Validity:** Checking transaction types, numeric amounts and date formats.
- **Consistency:** Standardising transaction categories.
- **Accuracy:** Flagging suspicious values for further verification rather than assuming they are incorrect.
- **Referential integrity:** Identifying transactions that do not match the agent register.

The cleaning process is designed to preserve traceability and avoid unnecessary loss of transaction records.

## Responsible Data Handling

The datasets used in this project are generated for analytical and educational purposes.

In real-world financial data processing, transaction and agent information should be handled with appropriate access controls, confidentiality safeguards and compliance with applicable data protection requirements, including Kenya's Data Protection Act, 2019.

## Author

**Daniel Kinyanjui Njenga**

BSc Computer Science  
Dedan Kimathi University of Technology

GitHub: [Daniel-hash-code](https://github.com/Daniel-hash-code)

---

*This project was completed as part of the PLP Data Analytics learning programme.*# Duka Sales Exploration and Mobile Money Agent Network Clean-Up

## Project Overview

This project focuses on two data analytics engagements using Python, Pandas, NumPy and Microsoft Excel.

The first engagement explores sales data from Duka Electronics to identify revenue patterns, branch performance, product performance and customer purchasing trends.

The second engagement audits and cleans mobile money agent transaction data, addressing duplicate records, inconsistent transaction types, missing amounts, potential outliers and unmatched agent records.

The project demonstrates practical data analytics skills, including data generation, exploratory data analysis, data cleaning, data transformation, Excel analysis, reusable Python functions and data quality reporting.

## Project Objectives

- Generate reproducible datasets for analysis.
- Explore sales performance across branches, products and sales channels.
- Identify meaningful revenue and transaction patterns.
- Audit and clean mobile money agent transaction records.
- Handle missing values, duplicates, inconsistent categories and potential outliers.
- Integrate transaction records with an agent register.
- Develop a reusable data-cleaning pipeline.
- Communicate findings through notebooks, Excel and CSV outputs.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and cleaning |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations and data generation |
| Jupyter Notebook / Google Colab | Analysis and documentation |
| Microsoft Excel | Spreadsheet analysis, summaries and visualisation |
| Git and GitHub | Version control and project hosting |
| OpenPyXL | Excel workbook support |

## Repository Structure

```text
plp-da-a3-duka-sales-and-agent-cleanup/
│
├── README.md
├── .gitignore
├── requirements.txt
├── generate_data.py
│
├── duka_sales_exploration.ipynb
├── agent_cleanup.ipynb
├── cleaning_pipeline.py
│
├── excel/
│   └── duka_branch_summary.xlsx
│
└── outputs/
    ├── premium_online_coast_capital.csv
    └── agent_transactions_clean.csv
```

**Note:** Raw generated datasets (`duka_sales.csv`, `agents.csv` and `agent_transactions.csv`) are excluded from version control. They can be recreated using `generate_data.py`.

## Engagement 1: Duka Sales Exploration

### Project Description

This engagement explores sales records from Duka Electronics across different branches, products, sales channels and dates.

The analysis focuses on understanding revenue distribution, identifying high-performing branches and products, and investigating purchasing patterns.

### Dataset Overview

- Original records: 1,000 sales transactions.
- Time period: 1 January 2026 – 29 June 2026.
- Branches: Nairobi, Mombasa, Nakuru, Kisumu and Eldoret.
- Products: Laptop, Tablet, Phone, Headphones and Charger.
- Sales channels: In-store, Online and Phone order.

### Key Findings

- Total revenue was **KES 71,792,500**.
- Nairobi was the highest-performing branch, generating **KES 26,106,100**.
- Eldoret recorded the lowest branch revenue at **KES 8,844,200**.
- Laptops generated the highest product revenue at **KES 41,535,000**.
- Tablets recorded the highest unit sales, with 691 units.
- April was the strongest month, generating **KES 13,518,300**.
- Weekend orders had a slightly higher average transaction value than weekday orders.
- Premium online purchases in Nairobi and Mombasa accounted for 83 orders worth **KES 10,218,000**.

### Deliverables

- `duka_sales_exploration.ipynb` – exploratory analysis and visualisations.
- `excel/duka_branch_summary.xlsx` – Excel-based branch analysis and summaries.
- `outputs/premium_online_coast_capital.csv` – filtered premium online sales for Nairobi and Mombasa.

## Engagement 2: Mobile Money Agent Network Clean-Up

### Project Description

This engagement focuses on auditing and cleaning mobile money agent transaction records and integrating them with an agent register.

The cleaning process addresses data quality issues while preserving valid transaction information and maintaining records that cannot be matched to the agent register.

### Data Quality Audit

The original transaction dataset contained **612 records**, including duplicate transaction IDs and records with missing or inconsistent values.

The audit identified:

| Data quality issue | Records identified |
|---|---:|
| Duplicate transaction IDs | 12 |
| Transaction types requiring standardisation | 376 |
| Missing or invalid amounts | 20 |
| Potential amount outliers | 40 |
| Unknown agent records | 7 |

### Cleaning Operations

The cleaning pipeline performs the following operations:

1. Removes duplicate transaction IDs while retaining the first occurrence.
2. Standardises transaction types into `Deposit` and `Withdrawal`.
3. Converts transaction amounts into numeric values.
4. Identifies missing or invalid transaction amounts.
5. Imputes missing amounts using the median.
6. Flags potential outliers using the Interquartile Range (IQR) method.
7. Normalises transaction dates and converts them into datetime values.
8. Merges transactions with the agent register.
9. Retains unmatched agent records and assigns them an `Unknown` county.

### Cleaning Results

| Validation measure | Final result |
|---|---:|
| Original transactions | 612 |
| Cleaned transactions | 600 |
| Duplicate transaction IDs remaining | 0 |
| Missing amounts remaining | 0 |
| Missing dates remaining | 0 |
| Imputed amounts | 20 |
| Flagged potential outliers | 40 |
| Unknown agent transactions retained | 7 |

The median transaction amount used for imputation was **KES 1,776.50**.

Potential outliers were flagged rather than automatically removed because unusually large transactions may represent legitimate business activity and require further investigation.

### County-Level Findings

- Nairobi recorded the highest combined transaction value at **KES 705,626**, across 180 transactions.
- Mombasa recorded the highest withdrawal value at **KES 368,592**.
- Nakuru recorded the highest average withdrawal amount at **KES 8,425.50**.
- Seven transactions could not be matched to the agent register and were retained with an `Unknown` county classification.

### Reusable Cleaning Pipeline

The cleaning logic is implemented in `cleaning_pipeline.py` through the reusable function:

```python
clean_agent_data(txns, agents)
```

The function accepts transaction data and the agent register, then returns the cleaned transaction dataset and a cleaning log.

This separates the cleaning logic from the notebook and makes it reusable in other data-processing workflows.

### Deliverables

- `agent_cleanup.ipynb` – data auditing, cleaning, analysis and reporting.
- `cleaning_pipeline.py` – reusable data-cleaning function.
- `outputs/agent_transactions_clean.csv` – cleaned transaction dataset.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Daniel-hash-code/plp-da-a3-duka-sales-and-agent-cleanup.git
```

### 2. Navigate into the project directory

```bash
cd plp-da-a3-duka-sales-and-agent-cleanup
```

### 3. Create a virtual environment (optional)

```bash
python -m venv .venv
```

On Windows PowerShell, activate it using:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Generate the datasets

Run the data generator from the project root:

```bash
python generate_data.py
```

This recreates the raw datasets required by the analysis notebooks.

### 6. Run the analysis

Open the notebooks using Jupyter Notebook or upload the project to Google Colab:

- `duka_sales_exploration.ipynb`
- `agent_cleanup.ipynb`

Run the notebook cells in sequence.

The agent-cleaning notebook uses `cleaning_pipeline.py` to perform the reusable cleaning operations.

## Data Quality Considerations

The project applies several data quality principles:

- **Completeness:** Identifying and handling missing transaction amounts and other incomplete records.
- **Uniqueness:** Removing duplicate transaction IDs.
- **Validity:** Checking transaction types, numeric amounts and date formats.
- **Consistency:** Standardising transaction categories.
- **Accuracy:** Flagging suspicious values for further verification rather than assuming they are incorrect.
- **Referential integrity:** Identifying transactions that do not match the agent register.

The cleaning process is designed to preserve traceability and avoid unnecessary loss of transaction records.

## Responsible Data Handling

The datasets used in this project are generated for analytical and educational purposes.

In real-world financial data processing, transaction and agent information should be handled with appropriate access controls, confidentiality safeguards and compliance with applicable data protection requirements, including Kenya's Data Protection Act, 2019.

## Author

**Daniel Kinyanjui Njenga**
