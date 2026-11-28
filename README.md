# Financial Reconciliation AI Agent

An educational project that compares bank statement transactions with accounting records, identifies reconciliation differences, and uses a Google ADK agent to explain issues for human review.

## Project goals

- Load bank statement data from CSV.
- Load accounting records from CSV.
- Match transactions using reference and transaction type.
- Identify amount mismatches.
- Identify entries missing from either dataset.
- Flag duplicate transaction keys.
- Explain findings and recommend investigation steps.

**Financial safety:** Python performs financial calculations and matching. The AI agent explains evidence; it must not invent facts or modify financial records. An authorized human must review and approve any correction.

## Technology

- Python
- Google Agent Development Kit (ADK)
- Gemini model through the Google AI API
- Pandas
- python-dotenv
- openpyxl
- SQLAlchemy and PostgreSQL driver (for the planned database stage)
- pytest

## Project structure

```text
Financial_Reconciliation_Agent/
├── reconciliation_agent/
│   ├── __init__.py
│   ├── agent.py
│   ├── tools.py
│   ├── matching.py
│   └── investigation.py
├── data/
│   ├── bank_statements/
│   │   └── bank_statement.csv
│   └── accounting_records/
│       └── accounting_records.csv
├── tests/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

Your project may contain additional files as development continues.

## 1. Create and activate a virtual environment

Run these commands in Windows CMD from the project folder:

```cmd
python -m venv venv
venv\Scripts\activate
```

Upgrade pip:

```cmd
python -m pip install --upgrade pip
```

## 2. Install dependencies

```cmd
pip install -r requirements.txt
```

## 3. Configure the Gemini API key

Create a `.env` file in the location loaded by your ADK setup. In the current project setup, this may be:

```text
reconciliation_agent/.env
```

Add your own key:

```env
GOOGLE_API_KEY=your_actual_api_key
```

Never put a real API key in Python source code or commit `.env` to Git.

## 4. Add the sample CSV files

Place the bank statement file at:

```text
data/bank_statements/bank_statement.csv
```

Place the accounting records file at:

```text
data/accounting_records/accounting_records.csv
```

Both CSV files should contain these columns:

```text
transaction_id,date,description,amount,type,reference
```

Use `DEBIT` or `CREDIT` consistently in the `type` column. Amounts should be numeric.

## 5. Test the Python reconciliation logic

From the project root:

```cmd
python -c "from reconciliation_agent.matching import reconcile_transactions; print(reconcile_transactions())"
```

Test the evidence supplied to the Investigation Agent:

```cmd
python -c "from reconciliation_agent.matching import get_reconciliation_issues; print(get_reconciliation_issues())"
```

The output depends on the CSV files currently in your `data` folders.

## 6. Start the ADK development interface

From the project root:

```cmd
adk web
```

Open the local address printed in the terminal (commonly `http://localhost:8000`) and select the `reconciliation_agent` agent.

## Matching approach

The current learning version matches records using:

- Transaction reference
- Transaction type (`DEBIT` or `CREDIT`)

It compares amounts using integer paise to avoid ordinary floating-point comparison errors.

This is a starter strategy, not a complete production accounting control. Real systems may also need to handle duplicate references, settlement-date differences, bank charges, currencies, reversals, refunds, partial payments, split transactions, and multiple bank accounts.

## Financial controls

- Validate all imported data.
- Keep original bank and accounting records unchanged.
- Do not let the language model calculate or alter financial totals.
- Do not automatically post journal entries or edit accounting records.
- Require an authorized human to approve corrections.
- Maintain audit logs for reconciliation runs and approvals.
- Never commit API keys, credentials, or real customer financial data to a public repository.

## Development roadmap

1. Load and validate bank and accounting CSV files.
2. Build and test deterministic transaction matching.
3. Add AI-assisted investigation explanations.
4. Generate an Excel reconciliation workbook.
5. Add automated tests and stronger duplicate handling.
6. Connect to PostgreSQL.
7. Expose a controlled API with FastAPI.
8. Add authentication, audit logging, monitoring, and deployment controls.

## Troubleshooting

### `ModuleNotFoundError`

Activate the virtual environment and install the dependencies:

```cmd
venv\Scripts\activate
pip install -r requirements.txt
```

### CSV file not found

Check that both CSV files are in the exact folders shown above. The Python code resolves paths relative to the project files.

### API key error

Check that `GOOGLE_API_KEY` is set in the `.env` file loaded by ADK. Do not share the key in screenshots or chat.

---

This is an educational starter project. Review and test all logic before using it with real financial data.
