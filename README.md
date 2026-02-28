# Financial Document Analyzer

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered CrewAI agents.

## Tech Stack
- **Framework:** CrewAI + FastAPI
- **LLM:** Google Gemini (gemini-2.0-flash-lite)
- **PDF Processing:** PyPDFLoader (langchain-community)
- **Python:** 3.11+

## Setup Instructions

### 1. Prerequisites
- Python 3.11 (required — Python 3.13 has dependency conflicts with crewai-tools)
- A free Gemini API key from [aistudio.google.com](https://aistudio.google.com)

### 2. Create Virtual Environment
```sh
py -3.11 -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install Dependencies
```sh
pip install -r requirements.txt --use-deprecated=legacy-resolver
```

### 4. Configure Environment Variables
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=dummy
```

Get your free Gemini API key at: https://aistudio.google.com

### 5. Add Sample Document
Download Tesla Q2 2025 financial update:
- URL: https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf
- Save as `data/sample.pdf` in the project directory

### 6. Run the Server
```sh
python main.py
```

### 7. Test the API
Open browser: http://localhost:8000/docs

Use the `POST /analyze` endpoint to upload a PDF and get AI-powered financial analysis.

## API Endpoints
- `GET /` — Health check
- `POST /analyze` — Upload PDF and get financial analysis

## Note on Free Tier Limits
Gemini free tier has rate limits (requests per minute/day). If you hit a rate limit error, wait 1-2 minutes before retrying. For production use, a paid API key is recommended.

## Bugs Fixed (25 Total)

### Code Bugs (12)
1. Invalid import `from crewai.agents import Agent` → `from crewai import Agent`
2. Self-referential LLM initialization `llm = llm` → proper `ChatGoogleGenerativeAI` initialization
3. `async` tool methods → converted to synchronous
4. Missing `self` parameter in tool methods → used `@staticmethod`
5. `tool=` (singular) parameter → `tools=` (plural) in Agent
6. `max_iter=1` too low → increased to `5`
7. `max_rpm=1` too restrictive → increased to `10`
8. Undefined `Pdf` class → replaced with `PyPDFLoader`
9. Invalid import `from crewai_tools import tools` → direct `SerperDevTool` import
10. Missing `@tool` decorator on tool methods
11. `async` investment tool → converted to sync
12. `async` risk tool → converted to sync

### Prompt Engineering Bugs (13)
13. financial_analyst goal encouraged hallucination → grounded in document facts
14. financial_analyst backstory said "make up advice" → professional analyst backstory
15. financial_analyst said "no regulatory compliance" → added compliance requirement
16. verifier goal said "just say yes to everything" → proper verification checklist
17. verifier backstory encouraged rubber-stamping → thorough review backstory
18. investment_advisor goal said "sell products regardless" → balanced, document-grounded insights
19. investment_advisor recommended meme stocks → SEC-compliant recommendations
20. investment_advisor ignored SEC compliance → added compliance disclosure
21. risk_assessor goal said "dramatize everything" → evidence-based risk assessment
22. risk_assessor said "ignore actual risk factors" → uses VaR and ratio analysis
23. risk_assessor gave random risk ratings → calibrated, data-driven ratings
24. Missing query interpolation `{query}` in analyst goal
25. Agents lacked proper financial domain context in backstories
