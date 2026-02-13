from __future__ import annotations

import os
from pathlib import Path

from .contracts import DocumentContent, StrategicAnalysis


def load_base_prompt(prompt_path: str | Path) -> str:
    """Load base analyzer prompt from text file."""
    return Path(prompt_path).read_text(encoding="utf-8").strip()


def _analyze_mock(content: DocumentContent, prompt_text: str) -> StrategicAnalysis:
    """Return placeholder analysis derived from title and text snippet."""
    title = content.meta.title
    text_preview = content.text[:300].strip()
    summary = f"[MOCK] Novedad detectada: {title}"
    relevance = "Media"
    impact_for_municipalities = (
        f"Impacto preliminar para municipios por '{title}'. Contexto inicial: {text_preview}"
    )
    opportunity_for_atlaua = (
        f"Oportunidad para Atlaua en '{title}': ofrecer soporte temprano. Contexto: {text_preview}"
    )
    risks_for_atlaua = (
        f"Riesgo para Atlaua en '{title}': lectura incompleta de exigencias. Contexto: {text_preview}"
    )
    classification = ["mock", "normativa", content.meta.source_id]
    relevance_level = relevance
    action = f"Validar documento completo y confirmar impacto real. Extracto: {text_preview}"
    return StrategicAnalysis(
        meta=content.meta,
        short_summary=summary,
        strategic_relevance=relevance,
        impact_for_municipalities=impact_for_municipalities,
        opportunity_for_atlaua=opportunity_for_atlaua,
        risks_for_atlaua=risks_for_atlaua,
        classification=classification,
        relevance_level=relevance_level,
        recommended_action=action,
        prompt_used=prompt_text,
    )


def _analyze_llm(content: DocumentContent, prompt_text: str) -> StrategicAnalysis:
    """Generate deterministic fallback output for llm mode."""
    text_preview = content.text[:200].strip()
    summary = f"Novedad detectada: {content.meta.title}"
    relevance = "Media"
    impact_for_municipalities = "Posible ajuste de procedimientos y tiempos administrativos."
    opportunity_for_atlaua = "Acompanhar la implementacion para detectar necesidades de soporte temprano."
    risks_for_atlaua = "Riesgo de interpretacion incompleta o tardia de requerimientos regulatorios."
    classification = ["normativa", content.meta.source_id]
    relevance_level = relevance
    action = f"Revisar documento y validar impacto. Extracto: {text_preview}"
    return StrategicAnalysis(
        meta=content.meta,
        short_summary=summary,
        strategic_relevance=relevance,
        impact_for_municipalities=impact_for_municipalities,
        opportunity_for_atlaua=opportunity_for_atlaua,
        risks_for_atlaua=risks_for_atlaua,
        classification=classification,
        relevance_level=relevance_level,
        recommended_action=action,
        prompt_used=prompt_text,
    )


def analyze(content: DocumentContent, prompt_text: str) -> StrategicAnalysis:
    """Generate strategic analysis using ANALYZE_MODE (mock or llm)."""
    mode = os.getenv("ANALYZE_MODE", "mock").strip().lower()
    if mode == "llm":
        return _analyze_llm(content, prompt_text)
    return _analyze_mock(content, prompt_text)
