FROM python:3.10-slim

RUN apt-get update && apt-get install -y 
    
WORKDIR /root

RUN apt-get update && apt-get install ffmpeg libsm6 libxext6  -y

COPY ./requirements.txt ./

RUN pip install --upgrade pip --no-cache-dir
RUN pip install -r ./requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
