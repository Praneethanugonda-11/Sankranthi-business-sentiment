
import logging
from tenacity import retry, stop_after_attempt, wait_exponential

from langchain_tavily import TavilySearch
from config import TAVILY_API_KEY


logger = logging.getLogger(__name__)

# Create Tavily search tool
search_tool = TavilySearch(
    max_results=5,
    topic="general",
    search_depth="basic",
    include_answer=False,
    include_raw_content=False
)


# Retry search if a temporary error occurs
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=1,
        min=2,
        max=10
    ),
    reraise=True
)
def search_web(query):

    return search_tool.invoke({
        "query": query
    })


# Search topics for each category
CATEGORY_TOPICS = {

    "cultural": (
        "festival celebrations traditions tourism "
        "temples public participation"
    ),

    "business": (
        "retail sales shopping textiles groceries "
        "electronics hospitality consumer spending"
    ),

    "harvesting": (
        "paddy sugarcane turmeric groundnut crop "
        "production mandi prices arrivals weather"
    )
}


def collect_research(state, regions):

    research = {}

    for category, topic in CATEGORY_TOPICS.items():

        query = (
            f"Sankranthi Pongal 2027 {topic} "
            f"in {state}, India. "
            f"Important regions: {', '.join(regions)}. "
            f"Find recent reliable news, official "
            f"government reports and market information."
        )

        logger.info(
            "Searching %s - %s",
            state,
            category
        )

        try:

            response = search_web(query)

            results = response.get("results", [])

            research[category] = []

            for item in results:

                research[category].append({

                    "title": item.get(
                        "title", "Unknown"
                    ),

                    "url": item.get(
                        "url", ""
                    ),

                    "content": item.get(
                        "content", ""
                    )[:2500],

                    "publication_date": "Unknown"

                })

        except Exception:

            logger.exception(
                "Search failed for %s - %s",
                state,
                category
            )

            research[category] = []

    return research


if __name__ == "__main__":

    print("Tavily research module loaded successfully!")
