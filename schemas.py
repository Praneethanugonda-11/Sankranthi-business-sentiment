
from typing import Literal
from pydantic import BaseModel, Field, HttpUrl


Sentiment = Literal[
    "Positive",
    "Negative",
    "Neutral",
    "Mixed",
    "Insufficient Data"
]


class Source(BaseModel):
    title: str
    url: HttpUrl
    publication_date: str = "Unknown"
    evidence_summary: str


class CategorySentiment(BaseModel):

    sentiment: Sentiment

    score: int = Field(
        ge=-100,
        le=100
    )

    confidence: int = Field(
        ge=0,
        le=100
    )

    key_findings: list[str]

    opportunities: list[str]

    risks: list[str]

    evidence: list[Source]

    data_gaps: list[str]


class StateReport(BaseModel):

    state: str

    regions: list[str]

    cultural: CategorySentiment

    business: CategorySentiment

    harvesting: CategorySentiment

    overall_conclusion: str


class FinalReport(BaseModel):

    festival: str

    analysis_period: str

    generated_at: str

    states: list[StateReport]

    overall_summary: str
