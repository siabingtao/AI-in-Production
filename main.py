from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from model import perform_analysis

# initialise app
app = FastAPI(title = 'Sentiment Analysis and Summarisation Pipeline for Food Reviews')

# define incoming requests schema
class ReviewRequest(BaseModel):
    review_text: str
    max_length: int = 100
    min_length: int = 25

class AnalysisResponse(BaseModel):
    sentiment: str
    sentiment_score: float
    summarised: str

@app.get("/")
def root():
    return {"message": "Welcome to the Sentiment Analysis and Summarisation Pipeline API. Go to /docs"}

@app.post("/analyse/", response_model = AnalysisResponse)
def analyse(request: ReviewRequest): #-> AnalysisResponse:
    try:
        analysis_result = perform_analysis(request.review_text, request.max_length, request.min_length)    
    except Exception as e:
        print(f"Error faced when analysing review: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    return analysis_result

if __name__ == "__main__":
    uvicorn.run(app, host = "0.0.0.0", port = 8000)
