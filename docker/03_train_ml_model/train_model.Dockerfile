FROM ghcr.io/astral-sh/uv:python3.13-alpine

RUN apt -y update && apt -y install git
RUN git clone https://github.com/misis-mlops2025/base.git 

WORKDIR /base
RUN uv sync

ENTRYPOINT [ "dvc", "repro" ]