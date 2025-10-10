# Запускаем hello world docker образ 
$ docker run hello-world

# Смотрим на image
$ docker images hello-world

# Запускаем тестово docker ubuntu по рекомендации hello world
$ docker run -it ubuntu bash

# Смотрим наш docker hello world
$ cd docker/01_hello_world
$ docker build --tag '01_hello_world' .
$ docker run 01_hello_world
$ docker run -it 01_hello_world bash

# Еще один hello world
$ cd docker/02_hello_world_with_htop
$ docker build --tag '02_hello_world_with_htop' .
$ docker run 02_hello_world_with_htop
$ docker run -it 02_hello_world_with_htop bash


# Демо инференса модели
$ docker compose build --no-cache
$ docker compose up 

# Для дебага
$ docker run -it --entrypoint bash 03_train_ml_model-train_model:latest

# Batch Inference 
$ docker build --tag '04_batch_inference'  . 
$ docker run 04_batch_inference 

# Online Inference 
$ export MODEL_PATH=/Users/avmysh/projs/2025/mlops_course/models/model.pkl
$ uv run fastapi run mlops_misis2025/inference/02_online_inference.py --port 80
$ uv run mlops_misis2025/inference/00_make_requests.py 

# In docker 
$ docker build --tag '05_online_inference'  . 
$ docker run 05_online_inference 
$ uv run mlops_misis2025/inference/00_make_requests.py 

