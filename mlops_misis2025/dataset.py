from pathlib import Path

from loguru import logger
from tqdm import tqdm
import typer
import yaml

from mlops_misis2025.config import PROCESSED_DATA_DIR, RAW_DATA_DIR, CONFIG_DIR, load_config

app = typer.Typer()


@app.command()
def main(
    new_arg: int = 5,
    input_path: Path = RAW_DATA_DIR / "dataset.csv",
    output_path: Path = PROCESSED_DATA_DIR / "dataset.csv",
    config_path: Path = CONFIG_DIR / "config.yaml",
):
    config = load_config(config_path)
    logger.info(f"{config=}")


if __name__ == "__main__":
    app()
