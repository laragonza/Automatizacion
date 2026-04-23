# columnas del dataset de trading financiero
# Counterparty, Nominal, Trade_Date, Product, Currency,
# Status, Trader, Maturity_Date, Interest_Rate, Source_System, Country

EXPECTED_COLUMNS = [
    "Counterparty", "Nominal", "Trade_Date", "Product", "Currency",
    "Status", "Trader", "Maturity_Date", "Interest_Rate", "Source_System", "Country"
]

VALIDATION_RULES = {
    # no pueden estar vacías
    "required_columns": [
        "Counterparty", "Nominal", "Trade_Date", "Product",
        "Currency", "Status", "Trader", "Maturity_Date"
    ],

    # tienen que ser fechas parseable
    "date_columns": ["Trade_Date", "Maturity_Date"],

    # numéricas y >= 0
    "nonneg_columns": ["Nominal", "Interest_Rate"],

    # Trade_Id tiene que ser único
    "id_columns": ["Trade_Id"],
}

REPORT_FILE_NAME = "validation_report"
REPORT_FORMAT = "xlsx"  # 'csv' o 'xlsx'
