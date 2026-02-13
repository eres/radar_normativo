from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from .contracts import StrategicAnalysis


def report(analysis: list[StrategicAnalysis], output_path: str | Path, title: str = "Radar Normativo") -> Path:
    """Write markdown report grouped by source and return output path."""
    generated_at = datetime.now(timezone.utc).isoformat()
    grouped: dict[str, list[StrategicAnalysis]] = defaultdict(list)

    for item in analysis:
        grouped[item.meta.source_name].append(item)

    lines: list[str] = [
        f"# {title}",
        "",
        f"_Generado: {generated_at}_",
        "",
    ]

    if not analysis:
        lines.append("No se encontraron novedades.")
        content = "\n".join(lines)
        destination = Path(output_path)
        destination.write_text(content, encoding="utf-8")
        return destination

    for source_name, source_items in grouped.items():
        lines.append(f"## {source_name}")
        lines.append("")
        for item in source_items:
            lines.append(f"- **{item.meta.title}**")
            lines.append(f"  - Resumen: {item.short_summary}")
            lines.append(f"  - Relevancia: {item.strategic_relevance}")
            lines.append(f"  - Nivel de relevancia: {item.relevance_level}")
            lines.append(f"  - Impacto para municipios: {item.impact_for_municipalities}")
            lines.append(f"  - Oportunidad para Atlaua: {item.opportunity_for_atlaua}")
            lines.append(f"  - Riesgos para Atlaua: {item.risks_for_atlaua}")
            lines.append(f"  - Clasificacion: {', '.join(item.classification)}")
            lines.append(f"  - Accion: {item.recommended_action}")
            lines.append(f"  - Enlace: {item.meta.url}")
        lines.append("")

    content = "\n".join(lines).strip() + "\n"
    destination = Path(output_path)
    destination.write_text(content, encoding="utf-8")
    return destination
