# Dockerfile

# use python 3.13 image
FROM python:3.13-slim

# set working directory
WORKDIR /app

# copy requirements file and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# run model download script
COPY download_model.py .
RUN python download_model.py

# copy fastapi app
COPY main.py .
COPY model.py .

# expose port
EXPOSE 8000

# use uvicorn to serve the app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]