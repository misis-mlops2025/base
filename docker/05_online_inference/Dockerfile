FROM python:3.9-slim

RUN apt -y update && apt -y install git 
RUN pip install uv
RUN git clone https://github.com/misis-mlops2025/base.git
COPY model.pickle /base/models/model.pickle
ENV MODEL_PATH="/base/models/model.pickle"

WORKDIR /base
RUN uv sync

ENTRYPOINT [ "uv", "run", "fastapi", "run", "mlops_misis2025/inference/02_online_inference.py.py", "--port", "80"]