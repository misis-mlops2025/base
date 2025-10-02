from mlops_misis2025.config import load_config


def test_load_dataset(config_path: str):
    config = load_config(config_path)
    assert config.model_params.model_type == "RandomForest"
