
from collections import Counter
from decimal import Decimal, InvalidOperation

from .tools import (
    load_bank_statement,
    load_accounting_records
)


def amount_to_paise(value):
    """Convert an amount into integer paise."""
    amount = Decimal(str(value))
    return int(amount * 100)


def reconcile_transactions() -> dict:
    """
    Compare bank transactions with accounting records.

    Primary matching key:
    Reference number + transaction type.
    """

    # Step 1: Load both datasets
    bank_result = load_bank_statement()
    accounting_result = load_accounting_records()

    if bank_result["status"] != "success":
        return bank_result

    if accounting_result["status"] != "success":
        return accounting_result

    bank_records = bank_result["sample_transactions"]
    accounting_records = accounting_result["accounting_records"]

    # Step 2: Create a matching key
    def get_key(record):
        reference = str(record["reference"]).strip().upper()
        transaction_type = str(record["type"]).strip().upper()

        return reference, transaction_type

    # Step 3: Count duplicate matching keys
    bank_counts = Counter(
        get_key(record) for record in bank_records
    )

    accounting_counts = Counter(
        get_key(record) for record in accounting_records
    )

    # Step 4: Prepare result categories
    results = {
        "matched": [],
        "amount_mismatch": [],
        "missing_accounting": [],
        "missing_bank": [],
        "duplicate_bank": [],
        "duplicate_accounting": []
    }

    processed_accounting = set()

    # Step 5: Compare each bank transaction
    for bank in bank_records:

        key = get_key(bank)

        # Check duplicate bank transactions
        if bank_counts[key] > 1:
            results["duplicate_bank"].append({
                "bank_transaction": bank,
                "reason": "Duplicate bank reference and type"
            })
            continue

        # Check duplicate accounting records
        if accounting_counts[key] > 1:
            results["duplicate_accounting"].append({
                "bank_transaction": bank,
                "reason": "Multiple accounting records found"
            })
            continue

        # Find corresponding accounting transaction
        matching_records = [
            record for record in accounting_records
            if get_key(record) == key
        ]

        # No corresponding accounting record
        if not matching_records:
            results["missing_accounting"].append(bank)
            continue

        accounting = matching_records[0]
        processed_accounting.add(key)

        # Step 6: Compare exact amounts
        bank_amount = amount_to_paise(bank["amount"])
        accounting_amount = amount_to_paise(
            accounting["amount"]
        )

        difference = bank_amount - accounting_amount

        comparison = {
            "bank_transaction": bank,
            "accounting_transaction": accounting,
            "difference": float(
                Decimal(difference) / Decimal(100)
            )
        }

        if difference == 0:
            results["matched"].append(comparison)

        else:
            results["amount_mismatch"].append(comparison)

    # Step 7: Find accounting records without bank entries
    for accounting in accounting_records:

        key = get_key(accounting)

        if bank_counts[key] == 0:
            if accounting_counts[key] > 1:
                results["duplicate_accounting"].append({
                    "accounting_transaction": accounting,
                    "reason": "Duplicate accounting reference and type"
                })
            else:
                results["missing_bank"].append(accounting)

    # Step 8: Prepare summary
    summary = {
        category: len(records)
        for category, records in results.items()
    }

    return {
        "status": "success",
        "summary": summary,
        "results": results
    }



def get_reconciliation_issues() -> dict:
    """
    Retrieve reconciliation issues for AI investigation.

    This tool provides actual Python-generated evidence.
    """

    report = reconcile_transactions()

    if report["status"] != "success":
        return report

    results = report["results"]

    return {
        "status": "success",

        "issue_summary": {
            "amount_mismatch": len(
                results["amount_mismatch"]
            ),

            "missing_accounting": len(
                results["missing_accounting"]
            ),

            "missing_bank": len(
                results["missing_bank"]
            ),

            "duplicate_bank": len(
                results["duplicate_bank"]
            ),

            "duplicate_accounting": len(
                results["duplicate_accounting"]
            )
        },

        "investigation_evidence": {
            "amount_mismatches": results["amount_mismatch"],

            "missing_accounting": results["missing_accounting"],

            "missing_bank": results["missing_bank"],

            "duplicate_bank": results["duplicate_bank"],

            "duplicate_accounting": results["duplicate_accounting"]
        }
    }
