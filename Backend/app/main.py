import os
import tempfile
from fastapi import FastAPI, HTTPException, UploadFile, File, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
from fastapi.responses import JSONResponse
from pathlib import Path
import shutil
import uuid

# Import alignment judge components
from judges.alignment_judge.evaluator import evaluate_problem_solution_alignment
from judges.alignment_judge.models import AlignmentResult

# Create FastAPI app
app = FastAPI(
    title="Neon Judge API",
    description="API for evaluating project solutions",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EvaluationRequest(BaseModel):
    problem: str
    solution: str
    
class EvaluationResponse(BaseModel):
    problem: str
    solution: str
    score: float
    feedback: str
    details: Optional[Dict[str, Any]] = None

@app.get("/")
async def root():
    return {"message": "Welcome to the Neon Judge API! See /docs for API documentation."}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

def create_temp_repo(solution: str) -> str:
    """Create a temporary git repository with the solution code."""
    temp_dir = tempfile.mkdtemp()
    repo_path = os.path.join(temp_dir, f"solution_{uuid.uuid4().hex}")
    os.makedirs(repo_path, exist_ok=True)
    
    # Write solution to a file (assuming it's code in a file)
    with open(os.path.join(repo_path, "solution.py"), 'w') as f:
        f.write(solution)
    
    # Initialize a git repo
    os.system(f'git init {repo_path}')
    os.system(f'cd {repo_path} && git add . && git commit -m "Initial commit"')
    
    return f"file://{repo_path}"

@app.post("/evaluate")
async def evaluate_solution(request: EvaluationRequest):
    try:
        # Create a temporary git repo with the solution
        repo_url = create_temp_repo(request.solution)
        
        # Evaluate the solution using the alignment judge
        result: AlignmentResult = evaluate_problem_solution_alignment(
            github_url=repo_url,
            extra_problem_text=request.problem
        )
        
        # Calculate a normalized score (0-1) from the 1-5 alignment score
        normalized_score = result.alignment_score / 5.0
        
        # Format the feedback
        feedback = f"""# Evaluation Results

## Problem Summary
{result.claimed_problem_summary}

## Solution Summary
{result.delivered_solution_summary}

## Alignment Score: {result.alignment_score}/5

## Verdict
{result.final_verdict}

## Missing Elements
"""
        for item in result.missing_elements:
            feedback += f"- {item}\n"
            
        feedback += "\n## Overengineering Signals\n"
        for item in result.overengineering_signals:
            feedback += f"- {item}\n"
            
        # Clean up the temporary repository
        shutil.rmtree(os.path.dirname(repo_url.replace("file://", "")))
        
        return EvaluationResponse(
            problem=request.problem,
            solution=request.solution,
            score=normalized_score,
            feedback=feedback,
            details=result.dict()
        )
        
    except Exception as e:
        # Clean up in case of error
        if 'repo_url' in locals():
            shutil.rmtree(os.path.dirname(repo_url.replace("file://", "")), ignore_errors=True)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)