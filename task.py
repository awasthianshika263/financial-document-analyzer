## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, FinancialDocumentTool

# BUG FIX #1 (Inefficient Prompt): Task description told the agent to "maybe solve" the query,
# use imagination, include fake URLs, and contradict itself. Fixed to be clear, specific,
# and grounded in the actual document content.
# BUG FIX #2 (Inefficient Prompt): expected_output told agent to include "made-up website URLs"
# and "scary-sounding market predictions". Fixed to expect structured, accurate output.
analyze_financial_document = Task(
    description=(
        "Analyze the financial document located at the provided file path to answer the user's query: {query}.\n"
        "Use the Financial Document Reader tool to extract the full text from the document at path: {file_path}.\n"
        "Identify and summarize:\n"
        "  1. Key financial metrics (revenue, profit/loss, EPS, margins, debt ratios, etc.)\n"
        "  2. Year-over-year or quarter-over-quarter trends\n"
        "  3. Business highlights and management commentary\n"
        "  4. Any red flags or areas of concern found in the data\n"
        "Base your analysis strictly on the document content. Do not fabricate data."
    ),
    expected_output=(
        "A structured financial analysis report containing:\n"
        "- Executive Summary (2-3 sentences)\n"
        "- Key Financial Metrics with actual figures from the document\n"
        "- Trend Analysis based on data in the document\n"
        "- Notable Business Highlights\n"
        "- Areas of Concern (if any, with supporting data)\n"
        "- Direct answer to the user's query: {query}\n"
        "All figures must be sourced from the document. No fabricated data or URLs."
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

# BUG FIX #3 (Inefficient Prompt): investment_analysis task told agent to "ignore the query",
# "make up connections", "recommend expensive crypto", and use "fake market research".
# Fixed to provide legitimate, document-grounded investment insights.
# BUG FIX #4: Was assigned to `financial_analyst` — should use `investment_advisor` agent.
investment_analysis = Task(
    description=(
        "Based on the financial analysis of the document at {file_path}, provide investment insights.\n"
        "Address the user's query: {query}\n"
        "Your analysis should include:\n"
        "  1. Company financial health assessment (liquidity, profitability, solvency)\n"
        "  2. Competitive positioning based on available data\n"
        "  3. Growth indicators and potential risks visible in the financials\n"
        "  4. Balanced investment perspective (both bullish and bearish cases)\n"
        "Clearly state that this is informational analysis, not personalized financial advice."
    ),
    expected_output=(
        "A balanced investment analysis report containing:\n"
        "- Financial Health Summary (with key ratios from the document)\n"
        "- Bullish Case (supported by document data)\n"
        "- Bearish Case (supported by document data)\n"
        "- Key Metrics to Monitor\n"
        "- Disclaimer: This is informational analysis only, not personalized investment advice.\n"
        "All claims must be backed by data from the provided document."
    ),
    # BUG FIX #4: was `agent=financial_analyst`, should be investment_advisor
    agent=investment_advisor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

# BUG FIX #5 (Inefficient Prompt): risk_assessment task told agent to "ignore actual risk factors",
# create "dramatic risk scenarios", and use "made-up financial institutions".
# Fixed to use proper risk assessment methodology.
# BUG FIX #6: Was assigned to `financial_analyst` — should use `risk_assessor` agent.
risk_assessment = Task(
    description=(
        "Conduct an evidence-based risk assessment of the financial document at {file_path}.\n"
        "Address the user's query: {query}\n"
        "Your risk assessment should cover:\n"
        "  1. Liquidity Risk (current ratio, quick ratio, cash flow analysis)\n"
        "  2. Credit/Solvency Risk (debt-to-equity, interest coverage ratio)\n"
        "  3. Market Risk (revenue concentration, geographic exposure)\n"
        "  4. Operational Risk (highlighted in the document)\n"
        "  5. Overall Risk Rating (Low / Medium / High) with justification from the data"
    ),
    expected_output=(
        "A structured risk assessment report containing:\n"
        "- Overall Risk Rating (Low/Medium/High) with justification\n"
        "- Liquidity Risk Analysis (with actual ratios from document)\n"
        "- Solvency Risk Analysis (with actual ratios from document)\n"
        "- Market & Operational Risk Factors\n"
        "- Risk Mitigation Recommendations (grounded in document data)\n"
        "All risk conclusions must reference specific figures from the provided document."
    ),
    # BUG FIX #6: was `agent=financial_analyst`, should be risk_assessor
    agent=risk_assessor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

# BUG FIX #7 (Inefficient Prompt): verification task told agent to "just guess", "hallucinate
# financial terms", and "say it's probably financial even if it's not".
# Fixed to perform actual document type verification.
# BUG FIX #8: Was assigned to `financial_analyst` — should use `verifier` agent.
verification = Task(
    description=(
        "Verify that the uploaded file at {file_path} is a legitimate financial document.\n"
        "Use the Financial Document Reader tool to read the document content.\n"
        "Check for:\n"
        "  1. Presence of financial sections (income statement, balance sheet, cash flow, etc.)\n"
        "  2. Financial terminology and numerical data\n"
        "  3. Document structure typical of financial reports\n"
        "  4. Any signs that this is NOT a financial document\n"
        "Return a clear verification result."
    ),
    expected_output=(
        "A verification report containing:\n"
        "- Document Type (e.g., Annual Report, Earnings Release, Balance Sheet, etc. — or 'Not a financial document')\n"
        "- Verification Status: VERIFIED / NOT VERIFIED\n"
        "- Evidence: specific sections or terms found that confirm document type\n"
        "- Any anomalies or missing expected financial sections\n"
        "Be accurate — do not classify non-financial documents as financial reports."
    ),
    # BUG FIX #8: was `agent=financial_analyst`, should be verifier
    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)
