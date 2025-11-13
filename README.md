# AI-in-Production
Project Submission for a Red Dragon AI Course that requires the use of a containerised service that serves deep learning services. 

I chose to use FastAPI and uvicorn for my web server, HuggingFace transformers for my deep learning models, and Docker for containerisation.

# Key Features:
### 1. The FastAPI exposes an endpoint that accepts a text review (e.g., food, movies, ..) and returns:
- Sentiment analysis: Emotional tone of the review (positive/negative/neutral) and a confidence score
- Text summarisation: Condensed summary of review
### 2. The entire application is packaged into a Docker image
- Python environment and models are containerised with the setup found in ```DockerFile```
### 3. The HuggingFace models are downloaded during the Docker image build step 
- During image build, ```download_model.py``` will be used to download models. This helps to prevent a cold start issue

# How to Set Up and Run
## 1. Clone the repository
```
git clone https://github.com/siabingtao/AI-in-Production.git
```
## 2. Build the Docker Image
First build will use a ```python3.13``` image to install the necessary dependencies found in ```requirements.txt```. It will then run ```download_model.py``` script to download the HuggingFace models
```
docker build -t ai-in-prod .
```
## 3. Run the Docker Container
```
docker run -d -p 8000:8000 --name test-ai-in-prod ai-in-prod
```
## 4. Test the API
API will be up and running at http://localhost:8000
To test:
- Go to http://localhost:8000/docs, click on /anaylse/ endpoint, then "Try it out". Type in the text in the request body, followed by "Execute".
![alt text](image.png)
![alt text](image-1.png)
- OR using curl
    ```
    curl -X POST "http://localhost:8000/analyse/" \ 
         -H 'Content-Type: application/json' \
         -d '{"review_text": "INPUT_TEXT_TO_BE_ANALYSED_HERE",
         "max_length": 100,
         "min_length": 25}'
    ```
    Response example:
    ```
    {
        "sentiment": "positive",
        "sentiment_score": 0.82,
        "summarised": "SUMMARISED_REVIEW"
    }
    ```

# Project Structure
```
├── Dockerfile              # Used to build production image 
├── download_models.py      # Script to download models during build, preventing cold-start problems
├── main.py                 # Handles FastAPI web server logic
├── model.py                # Handles sentiment analysis and text summarisation pipeline
├── requirements.txt        # Python dependencies
└── README.md               
```





