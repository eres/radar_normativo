from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import os

from dotenv import load_dotenv
import yaml

from .analyze import analyze, load_base_prompt
from .extract import extract
from .fetch import fetch
from .report import report


@dataclass(frozen=True)
class SourceConfig:
    id: str
    nombre: str
    url: str
    enabled: bool = True


def load_sources(yaml_path: str | Path) -> list[SourceConfig]:
    """Read source definitions from YAML file."""
    raw = yaml.safe_load(Path(yaml_path).read_text(encoding="utf-8")) or {}
    source_dicts = raw.get("sources", [])
    sources: list[SourceConfig] = []

    for item in source_dicts:
        sources.append(
            SourceConfig(
                id=item["id"],
                nombre=item["nombre"],
                url=item["url"],
                enabled=item.get("enabled", True),
            )
        )

    return sources


def run() -> Path:
    """Orchestrate weekly pipeline using explicit data contracts."""
    load_dotenv()

    project_root = Path(__file__).resolve().parent.parent
    prompt_path = project_root / "prompts" / "analizador_base.txt"
    sources_path = project_root / "config" / "sources.yaml"
    max_docs_per_run = int(os.getenv("MAX_DOCS_PER_RUN", "5"))
    prompt_text = load_base_prompt(prompt_path)
    sources = load_sources(sources_path)

    all_analysis = []
    seen_urls: set[str] = set()
    processed_docs = 0
    for source in sources:
        if processed_docs >= max_docs_per_run:
            break
        if not source.enabled:
            continue
        metas = fetch(source.id, source.nombre, source.url)
        for meta in metas:
            if processed_docs >= max_docs_per_run:
                break
            if meta.url in seen_urls:
                continue
            seen_urls.add(meta.url)
            content = extract(meta)
            analysis = analyze(content, prompt_text)
            all_analysis.append(analysis)
            processed_docs += 1

    output_dir = project_root / os.getenv("OUTPUT_DIR", "reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = datetime.now().strftime("reporte_%Y%m%d.md")
    report_path = output_dir / filename
    return report(all_analysis, report_path)


if __name__ == "__main__":
    output = run()
    print(f"Reporte generado en: {output}")
