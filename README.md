# FinSight – Personal Finance & Expense Analytics

FinSight is a Python-based personal finance management and expense analytics application built using Streamlit.

It helps users monitor income, track expenses, manage monthly budgets, analyse financial trends, and generate downloadable financial reports through an interactive dashboard.

## Features

### 1. Financial Dashboard
- Total income, expenses, savings and savings rate.
- Monthly income vs expenses visualisation.
- Category-wise expense breakdown.
- Recent transaction overview.
- Responsive financial summary cards.

### 2. Transaction Management
- Add new income and expense transactions.
- Edit existing transactions.
- Delete transactions.
- Search using transaction descriptions or IDs.
- Filter transactions by type, category and payment method.

### 3. Financial Analytics
- Monthly income, expense and savings trends.
- Payment method analysis.
- Category-wise spending percentages.
- Monthly category-wise expense heatmap.
- Highest and lowest expense insights.
- Interactive filters for month, category and transaction type.

### 4. Budget Management
- Set monthly budgets for different categories.
- Track category-wise spending.
- Calculate remaining budgets.
- Monitor overall budget usage.
- Receive alerts when budgets approach or exceed their limits.

### 5. Data Export and Financial Reports
- Export transactions as CSV.
- Export transactions as Excel.
- Generate downloadable PDF financial reports.
- Generate reports using the selected analytics filters.

### 6. Application Logging
- Record application startup events.
- Track successful transaction operations.
- Record budget updates.
- Track PDF report generation.
- Record PDF report generation errors.
- Automatically rotate large log files.

## Application Screenshots

### Dashboard
![FinSight Dashboard](screenshots/dashboard.png)

### Financial Analytics
![FinSight Analytics](screenshots/analytics.png)

### Transaction Management
![FinSight Transactions](screenshots/transactions.png)

### Budget Management
![FinSight Budgets](screenshots/budgets.png)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Plotly | Interactive charts |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation and heatmaps |
| ReportLab | PDF report generation |
| OpenPyXL | Excel file handling |
| SymPy | Symbolic mathematics utilities used by the report generator |
| HTML & CSS | Custom interface styling |
| Logging | Application activity tracking |

## Project Structure

```text
FinSight/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   └── style.css
│
├── config/
│   └── budgets.json
│
├── data/
│   └── transactions.csv
│
├── logs/
│   └── .gitkeep
│
├── reports/
│   └── .gitkeep
│
├── screenshots/
│   ├── dashboard.png
│   ├── analytics.png
│   ├── transactions.png
│   └── budgets.png
│
├── src/
│   ├── analytics.py
│   ├── budget_manager.py
│   ├── data_generator.py
│   ├── logger.py
│   ├── report_generator.py
│   ├── transaction_manager.py
│   └── visualizations.py
│
├── app.py
├── main.py
├── test_budget.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites
- Python 3.10 or above
- Git
- pip package manager

### Step 1: Clone the repository

```bash
git clone https://github.com/Chandan2089/FinSight.git
```

### Step 2: Navigate to the project directory

```bash
cd FinSight
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

## Dataset Structure

FinSight uses a CSV file named `transactions.csv`, stored inside the `data/` directory.

The dataset must contain these columns:

| Column | Description |
|---|---|
| Transaction_ID | Unique transaction identifier |
| Date | Transaction date |
| Description | Transaction description |
| Category | Transaction category |
| Type | Income or Expense |
| Amount | Numeric transaction amount |
| Payment_Method | Payment method used |

### Dataset Requirements
- Column names must match the specified names.
- Transaction types must be `Income` or `Expense`.
- Amount values must be numeric.
- Dates must be valid.
- Transaction IDs should be unique.
- Required fields should not contain missing values.

The application currently uses synthetic transaction data for demonstration and testing.

Other compatible financial datasets can be used after adapting them to the required structure.

## Application Logging

FinSight uses Python's built-in `logging` module to record important application events.

Log files are stored locally in:

```text
logs/
└── finsight.log
```

The logging system records application startup, transaction operations, budget updates, PDF report generation and report-generation errors.

Log files are excluded from GitHub using `.gitignore`. The `logs/.gitkeep` file preserves the directory in the repository.

## Interface Design

FinSight features a custom dark fintech interface with:
- Charcoal and dark backgrounds.
- Orange primary accent colour.
- Purple secondary accent colour.
- Custom SVG branding.
- Inter and Space Grotesk typography.
- CSS Grid and Flexbox layouts.
- Responsive dashboard components.
- Consistent styling across all four application pages.

## Testing

The application has undergone functional testing across all four pages:
- Dashboard
- Analytics
- Transactions
- Budgets

The following functionality has been tested:
- Financial calculations.
- Transaction creation, editing and deletion.
- Transaction search and filtering.
- Budget calculations and updates.
- Interactive charts and visualisations.
- CSV and Excel exports.
- PDF report generation.
- Application logging.
- Responsive layouts.

## Future Improvements

Potential future enhancements include:
- Integration with additional real-world financial datasets.
- Multi-user functionality.
- Database integration.
- User authentication.
- Advanced financial forecasting.
- Additional financial analytics.

## Author

**Chandan Kumar Gautam**

B.Tech Computer Science and Engineering (Data Science) Student

## Project Information

**Project Name:** FinSight – Personal Finance & Expense Analytics

**Category:** Python Development / Data Analytics

**Version:** 1.0

**Status:** Core Features Completed
