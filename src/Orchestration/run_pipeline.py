import subprocess
import sys
import argparse
import logging
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
PYTHON = sys.executable

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "pipeline.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def run_step(name, script, *args):
    script_path = PROJECT_ROOT / script

    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")

    logger.info("STARTING: %s", name)

    subprocess.run(
        [PYTHON, str(script_path), *args],
        cwd=PROJECT_ROOT,
        check=True
    )

    logger.info("COMPLETED: %s", name)


def run_pipeline(initial_load=False):

    try:
        if initial_load:
            run_step(
                "Source Data Extraction",
                "src/Extraction/extract_tables.py"
            )

            run_step(
                "Initial Raw Data Loading",
                "src/Loading/load_raw_data.py"
            )

        else:
            run_step(
                "Incremental Data Loading",
                "src/Loading/incremental_loading.py"
            )

        run_step(
            "dbt Transformations",
            "src/Orchestration/run_dbt.py",
            "build"
        )

        logger.info("PIPELINE COMPLETED SUCCESSFULLY!")

    except subprocess.CalledProcessError as error:
        logger.error(
            "PIPELINE FAILED. Exit code: %s",
            error.returncode
        )
        sys.exit(error.returncode)

    except Exception:
        logger.exception("PIPELINE FAILED")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Online Retail Data Platform Orchestrator"
    )

    parser.add_argument(
        "--initial-load",
        action="store_true",
        help="Extract and replace raw warehouse tables before dbt"
    )

    args = parser.parse_args()

    run_pipeline(initial_load=args.initial_load)
