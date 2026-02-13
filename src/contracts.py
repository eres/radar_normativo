from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentMeta:
    """Minimal metadata discovered during fetch stage."""

    source_id: str
    source_name: str
    title: str
    url: str
    observed_at: str


@dataclass(frozen=True)
class DocumentContent:
    """Normalized content fetched for a single document."""

    meta: DocumentMeta
    text: str
    extracted_at: str


@dataclass(frozen=True)
class StrategicAnalysis:
    """Simple strategic output generated from document content."""

    meta: DocumentMeta
    short_summary: str
    strategic_relevance: str
    impact_for_municipalities: str
    opportunity_for_atlaua: str
    risks_for_atlaua: str
    classification: list[str]
    relevance_level: str
    recommended_action: str
    prompt_used: str
