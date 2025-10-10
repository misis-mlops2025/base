FROM python:3.13-slim

RUN apt -y update && apt -y install git 
RUN pip install uv
RUN git clone https://github.com/misis-mlops2025/base.git

WORKDIR /base
RUN uv sync

ENTRYPOINT [ "uv", "run", "mlops_misis2025/inference/01_batch_inference.py"]
