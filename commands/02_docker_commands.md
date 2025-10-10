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
$ 

