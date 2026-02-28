## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import PyPDFLoader
from crewai.tools import tool

## Creating search tool - using BaseTool instead of crewai_tools to avoid embedchain conflict
from crewai.tools import BaseTool
from pydantic import Field

class SerperSearchTool(BaseTool):
    name: str = "Internet Search"
    description: str = "Search the internet for current financial information and news."
    api_key: str = Field(default="")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.api_key = os.getenv("SERPER_API_KEY", "")

    def _run(self, query: str) -> str:
        try:
            import requests
            url = "https://google.serper.dev/search"
            headers = {"X-API-KEY": self.api_key, "Content-Type": "application/json"}
            response = requests.post(url, json={"q": query}, headers=headers)
            if response.status_code == 200:
                results = response.json().get("organic", [])
                return "\n".join([f"{r.get('title')}: {r.get('snippet')}" for r in results[:5]])
            return f"Search unavailable. Query was: {query}"
        except Exception:
            return f"Search unavailable. Query was: {query}"

search_tool = SerperSearchTool()

## Creating custom pdf reader tool
class FinancialDocumentTool:

    @staticmethod
    @tool("Financial Document Reader")
    def read_data_tool(path: str = 'data/sample.pdf') -> str:
        """Tool to read and extract text from a PDF financial document.

        Args:
            path (str): Path to the PDF file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full text content of the financial document.
        """
        loader = PyPDFLoader(path)
        docs = loader.load()

        full_report = ""
        for data in docs:
            content = data.page_content
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")
            full_report += content + "\n"

        return full_report


## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    @tool("Investment Analyzer")
    def analyze_investment_tool(financial_document_data: str) -> str:
        """Analyze financial document data for investment insights.

        Args:
            financial_document_data (str): Raw text from a financial document.

        Returns:
            str: Processed financial document data ready for analysis.
        """
        processed_data = financial_document_data
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1
        return processed_data


## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    @tool("Risk Assessor")
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """Create a risk assessment from financial document data.

        Args:
            financial_document_data (str): Raw text from a financial document.

        Returns:
            str: Risk assessment results.
        """
        return "Risk assessment functionality to be implemented"
