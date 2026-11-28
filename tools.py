
from pathlib import Path
import pandas as pd



def load_bank_statement() -> dict:
    """
    Load the sample bank statement and return
    transaction information.

    The file location is fixed for security.
    """

    # 1. Find the project root directory
    project_root = Path(__file__).resolve().parent.parent

    # 2. Define the bank statement location
    file_path = (
        project_root
        / "data"
        / "bank_statements"
        / "bank_statement.csv"
    )

    # 3. Check whether the file exists
    if not file_path.exists():
        return {
            "status": "error",
            "message": "Bank statement file not found."
        }

    try:
        # 4. Read CSV using Pandas
        df = pd.read_csv(file_path)

        # 5. Validate required columns
        required_columns = {
            "transaction_id",
            "date",
            "description",
            "amount",
            "type",
            "reference"
        }

        missing_columns = required_columns - set(df.columns)

        if missing_columns:
            return {
                "status": "error",
                "message": "Missing required columns.",
                "missing_columns": sorted(missing_columns)
            }

        # 6. Validate amount values
        df["amount"] = pd.to_numeric(
            df["amount"], errors="coerce"
        )

        if df["amount"].isna().any():
            return {
                "status": "error",
                "message": "Invalid or missing transaction amounts."
            }

        # 7. Calculate transaction summary
        debit_count = int(
            (df["type"].str.upper() == "DEBIT").sum()
        )

        credit_count = int(
            (df["type"].str.upper() == "CREDIT").sum()
        )

        # 8. Return structured information
        return {
            "status": "success",
            "total_transactions": len(df),
            "debit_transactions": debit_count,
            "credit_transactions": credit_count,
            "total_debits": float(
                df.loc[
                    df["type"].str.upper() == "DEBIT",
                    "amount"
                ].sum()
            ),
            "total_credits": float(
                df.loc[
                    df["type"].str.upper() == "CREDIT",
                    "amount"
                ].sum()
            ),
            "sample_transactions": df.head(5).to_dict(
                orient="records"
            )
        }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Unable to read statement: {str(e)}"
        }



def load_accounting_records() -> dict:
    """
    Load accounting records from CSV
    and return transaction information.
    """

    # Step 1: Find project root directory
    project_root = Path(__file__).resolve().parent.parent

    # Step 2: Define accounting file location
    file_path = (
        project_root
        / "data"
        / "accounting_records"
        / "accounting_records.csv"
    )

    # Step 3: Check whether file exists
    if not file_path.exists():
        return {
            "status": "error",
            "message": "Accounting records file not found."
        }

    try:
        # Step 4: Read CSV file
        df = pd.read_csv(file_path)

        # Step 5: Validate required columns
        required_columns = {
            "transaction_id",
            "date",
            "description",
            "amount",
            "type",
            "reference"
        }

        missing_columns = required_columns - set(df.columns)

        if missing_columns:
            return {
                "status": "error",
                "message": "Missing required columns.",
                "missing_columns": sorted(missing_columns)
            }

        # Step 6: Validate amount
        df["amount"] = pd.to_numeric(
            df["amount"],
            errors="coerce"
        )

        if df["amount"].isna().any():
            return {
                "status": "error",
                "message": "Invalid or missing transaction amounts."
            }

        # Step 7: Calculate debit and credit totals
        debit_records = df[
            df["type"].str.upper() == "DEBIT"
        ]

        credit_records = df[
            df["type"].str.upper() == "CREDIT"
        ]

        # Step 8: Return structured data
        return {
            "status": "success",
            "total_transactions": len(df),

            "debit_transactions": len(debit_records),
            "credit_transactions": len(credit_records),

            "total_debits": float(
                debit_records["amount"].sum()
            ),

            "total_credits": float(
                credit_records["amount"].sum()
            ),

            "accounting_records": df.to_dict(
                orient="records"
            )
        }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Unable to read accounting records: {str(e)}"
        }
