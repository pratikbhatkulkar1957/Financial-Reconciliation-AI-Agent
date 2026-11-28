from google.adk.agents.llm_agent import Agent

# Import our Python tool
from .tools import (
    load_bank_statement,
    load_accounting_records
)

from .matching import reconcile_transactions
from .investigation import investigation_agent
#Define the AI model
MODEL = 'gemini-3.5-flash'


root_agent = Agent(
    name='reconciliation_coordinator',
    model=MODEL,
   
    description=(
        "Coordinates bank and accounting"
        "transaction reconciliation"
    ),
    instruction="""
    You are a professional financial
    reconciliation coordinator

    your Responsibilities:
    1.understand the user's reconciliation request
    2.Ask for missing information if necessary
    3.explain the reconcilation process to the user
    4.Identify whether the user data validation transaction matching or investigation
    5. Never invent finacial transaction data or make up information
    6.never modify finacial record without approval from the user
    Be accurate , professional and clear in your responses
""",
   tools=[load_bank_statement,load_accounting_records,reconcile_transactions],

    sub_agents=[
        investigation_agent
    ]
)
