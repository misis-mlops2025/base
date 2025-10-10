# устанавливаем dvc
$ uv add dvc 

# инициализируем dvc
$ dvc init

# генерируем данные 
$ uv run mlops_misis2025/dataset.py

# добавляем remote для dvc 
$ dvc remote add -d local_storage /Users/avmysh/dvc_storage 

# добавляем файл для отслеживания в DVC
$ dvc add data/external/some_external_data.csv

# пушим файл в хранилище
$ dvc push

# написание пайплайна
$ dvc stage add -n make_data -p random_state -d mlops_misis2025/dataset.py -o data/raw/X_train.csv -o data/raw/y_train.csv -o data/raw/X_test.csv -o data/raw/y_test.csv uv run mlops_misis2025/dataset.py

# запуск пайплайна
$ dvc repro
