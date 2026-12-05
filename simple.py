from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AQ.Ab8RN6JuhZ7xo3qq7JZMILR2VM2VF5jjraZYpX4KqiAS6uoIZA"
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke ("""# Project: South Indian Sankranthi Festival Sentiment Analysis Using LangChain and Gemini

**Objective:**

To develop an automated AI-based research system that analyzes cultural, business and agricultural sentiment surrounding the upcoming Sankranthi/Pongal festival across Andhra Pradesh, Telangana, Tamil Nadu, Kerala and Karnataka.

**Methodology:**

1. Identified important commercial, agricultural and cultural regions across the five South Indian states.
2. Used Gemini with Google Search grounding to research relevant regional websites, government portals and business reports.
3. Analyzed cultural activities, consumer shopping trends, retail opportunities, agricultural production and market indicators.
4. Consolidated state-wise findings using LangChain prompt templates and Gemini.
5. Used Pydantic structured output to validate the response and generate JSON reports.

**Technologies Used:**

- Python
- LangChain
- Google Gemini API
- Prompt Engineering
- Google Search Grounding
- Pydantic
- JSON

**Expected Outcome:**

An automated, evidence-based regional sentiment report that helps understand festival-related business opportunities, cultural trends and agricultural market conditions across South India.""")
print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)