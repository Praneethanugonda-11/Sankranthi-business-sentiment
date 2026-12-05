
import json
import logging
from datetime import datetime, timezone

from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY, GEMINI_MODEL
from prompts import PROMPT
from schemas import StateReport, FinalReport


logger = logging.getLogger(__name__)


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY,
    max_retries=2
)


# Request structured JSON output
structured_llm = llm.with_structured_output(
    StateReport,
    method="json_schema"
)


# LangChain prompt and model pipeline
analysis_chain = PROMPT | structured_llm


def analyze_state(state, regions, research):

    logger.info("Gemini analysing %s", state)

    research_text = json.dumps(
        research,
        ensure_ascii=False
    )

    result = analysis_chain.invoke({

        "state": state,

        "regions": ", ".join(regions),

        "research": research_text

    })

    return result


def create_final_report(state_reports):

    conclusions = [
        f"{report.state}: {report.overall_conclusion}"
        for report in state_reports
    ]

    summary = " | ".join(conclusions)

    final_report = FinalReport(

        festival="Sankranthi/Pongal 2027",

        analysis_period="December 2026 - January 2027",

        generated_at=datetime.now(
            timezone.utc
        ).isoformat(),

        states=state_reports,

        overall_summary=summary

    )

    return final_report


if __name__ == "__main__":

    print("Gemini analyzer module loaded successfully!")

    structured_llm = llm.with_structured_output(
    StateReport,
    method="json_schema"
)
analysis_chain = PROMPT | structured_llm