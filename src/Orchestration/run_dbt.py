
import os
import subprocess
import sys
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env", override=True)

DBT_PROJECT = PROJECT_ROOT / "dbt_project"

if __name__ == "__main__":
    DBT_EXECUTABLE = Path(sys.executable).parent / "dbt.exe"
    command = [str(DBT_EXECUTABLE), *sys.argv[1:]]

    try:
        subprocess.run(
            command,
            cwd=DBT_PROJECT,
            env=os.environ.copy(),
            check=True
        )
    except subprocess.CalledProcessError as error:
        print(f"dbt command failed with exit code {error.returncode}")
        sys.exit(error.returncode)

