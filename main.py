
import json
import logging
import os
import tempfile

from regions import REGIONS
from config import validate_settings
from sources import collect_research
from analyzer import analyze_state, create_final_report


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def save_json_safely(data, filepath):

    os.makedirs(
        os.path.dirname(filepath),
        exist_ok=True
    )

    fd, temp_path = tempfile.mkstemp(
        dir=os.path.dirname(filepath),
        suffix=".tmp"
    )

    try:

        with os.fdopen(
            fd,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        os.replace(temp_path, filepath)

    except Exception:

        if os.path.exists(temp_path):
            os.remove(temp_path)

        raise


# Main application function
def main():

    print("Sankranthi Sentiment Project Started!")

    # Check API keys
    validate_settings()

    reports = []

    # Analyse all five states
    for state, regions in REGIONS.items():

        logger.info("Starting analysis for %s", state)

        try:

            # Collect online research
            research = collect_research(
                state,
                regions
            )

            # Analyse using Gemini
            report = analyze_state(
                state,
                regions,
                research
            )

            reports.append(report)

            logger.info(
                "Completed analysis for %s",
                state
            )

        except Exception:

            logger.exception(
                "Analysis failed for %s",
                state
            )

    # Verify all states completed
    if len(reports) != len(REGIONS):

        raise RuntimeError(
            f"Only {len(reports)} of "
            f"{len(REGIONS)} states completed."
        )

    # Consolidate final report
    final_report = create_final_report(reports)

    # Save JSON output
    output_path = os.path.join(
        "output",
        "sankranthi_2027_sentiment.json"
    )

    save_json_safely(
        final_report.model_dump(mode="json"),
        output_path
    )

    print("\nAnalysis completed successfully!")

    print("Final JSON saved at:", output_path)


# Execute application
if __name__ == "__main__":

    try:
        main()

    except Exception:

        logger.exception(
            "Project execution failed"
        )
