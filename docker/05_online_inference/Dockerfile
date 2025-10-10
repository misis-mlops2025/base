FROM python:3.9-slim

RUN apt -y update && apt -y install git 
RUN pip install uv
RUN git clone https://github.com/misis-mlops2025/base.git
COPY model.pkl /base/models/model.pkl
ENV MODEL_PATH="/base/models/model.pkl"

WORKDIR /base
RUN uv sync

ENTRYPOINT [ "uv", "run", "fastapi", "run", "/base/mlops_misis2025/inference/02_online_inference.py", "--port", "80"]