
import subprocess
import sys
from pathlib import Path
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parent

PIPELINE_STEPS = [
    ("1. Binance API Ingestion", "src/bitcoin_api_ingestion.py"),
    ("2. Silver Transformation", "src/transformation/bitcoin_silver_transformation.py"),
    ("3. Gold Aggregation", "src/transformation/bitcoin_gold_aggregation.py"),
    ("4. Gold to SQLite", "src/analytics/load_gold_to_sqlite.py"),
    ("5. AI Price Prediction", "src/prediction/bitcoin_price_prediction.py"),
    ("6. Prediction Evaluation", "src/analytics/evaluate_bitcoin_predictions.py"),
]


def run_pipeline():

    start_time = datetime.now()

    print("=" * 60)
    print("Y2TEKBOT - BITCOIN AI MASTER PIPELINE")
    print("=" * 60)

    for step_name, script_path in PIPELINE_STEPS:

        print(f"\nStarting: {step_name}")
        print("-" * 60)

        full_path = PROJECT_DIR / script_path

        if not full_path.exists():
            raise FileNotFoundError(
                f"Script not found: {full_path}"
            )

        result = subprocess.run(
            [sys.executable, str(full_path)],
            cwd=PROJECT_DIR,
            check=False
        )

        if result.returncode != 0:
            print(f"\nPIPELINE FAILED: {step_name}")
            sys.exit(result.returncode)

        print(f"Completed: {step_name}")

    end_time = datetime.now()

    print("\n" + "=" * 60)
    print("Y2TEKBOT PIPELINE COMPLETED SUCCESSFULLY!")
    print(f"Start time: {start_time}")
    print(f"End time: {end_time}")
    print(f"Duration: {end_time - start_time}")
    print("=" * 60)


if __name__ == "__main__":
    run_pipeline()
