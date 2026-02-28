from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid

from crewai import Crew, Process

from agents import financial_analyst, verifier, investment_advisor, risk_assessor

# BUG FIX #1: `analyze_financial_document` was imported from task.py with the same name
# as the FastAPI endpoint function below, causing a name collision — the import was being
# silently overwritten by the function definition (or vice versa).
# Fixed by renaming the imported task objects to avoid collision.
from task import (
    analyze_financial_document as analyze_task,
    verification as verification_task,
    investment_analysis as investment_task,
    risk_assessment as risk_task,
)

app = FastAPI(
    title="Financial Document Analyzer",
    description="AI-powered financial document analysis using CrewAI agents",
    version="1.0.0"
)


def run_crew(query: str, file_path: str = "data/sample.pdf") -> str:
    """Run the full CrewAI pipeline on the provided financial document.

    Args:
        query (str): User's analysis query.
        file_path (str): Path to the uploaded PDF file.

    Returns:
        str: Final crew analysis result.
    """
    # BUG FIX #2: Original run_crew only used `financial_analyst` and `analyze_financial_document`.
    # The other agents (verifier, investment_advisor, risk_assessor) and tasks were defined but
    # never included in the Crew — defeating the multi-agent design entirely.
    # Fixed to include all agents and tasks in a proper sequential pipeline.
    financial_crew = Crew(
        agents=[verifier, financial_analyst, investment_advisor, risk_assessor],
        tasks=[verification_task, analyze_task, investment_task, risk_task],
        process=Process.sequential,
        verbose=True,
    )

    # BUG FIX #3: `file_path` was accepted as a parameter but never passed into the crew kickoff.
    # Tasks need `file_path` in their inputs to read the correct uploaded file.
    result = financial_crew.kickoff(inputs={"query": query, "file_path": file_path})
    return str(result)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"message": "Financial Document Analyzer API is running", "status": "healthy"}


# BUG FIX #4: This function was named `analyze_financial_document` — same as the imported task.
# The import `from task import analyze_financial_document` was being shadowed by this function.
# Renamed to `analyze_document` to eliminate the collision.
@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document and provide key financial insights")
):
    """Analyze a financial document and provide comprehensive investment analysis.

    - **file**: PDF financial document to analyze
    - **query**: Specific question or analysis focus (optional)
    """
    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"

    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)

        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        # Validate query
        if not query or query.strip() == "":
            query = "Analyze this financial document and provide key financial insights"

        # Run the full multi-agent crew pipeline
        response = run_crew(query=query.strip(), file_path=file_path)

        return {
            "status": "success",
            "query": query,
            "analysis": response,
            "file_processed": file.filename
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing financial document: {str(e)}"
        )

    finally:
        # Clean up uploaded file after processing
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception:
                pass  # Ignore cleanup errors


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
