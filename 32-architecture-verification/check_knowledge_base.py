"""Validate repository-local Markdown links and concept metadata."""

from collections import Counter
from functools import lru_cache
import json
import os
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "id", "title", "category", "architecture_levels", "quality_attributes",
    "status", "source_type", "references", "related", "last_verified",
}


@lru_cache(maxsize=None)
def markdown_body(path):
    content = path.read_text()
    if content.startswith("---\n"):
        _, separator, body = content[4:].partition("\n---\n")
        if separator:
            content = body
    lines = []
    fence = None
    for line in content.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            token, trailing = marker.groups()
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not trailing.strip():
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return "\n".join(lines)


@lru_cache(maxsize=None)
def heading_anchors(path):
    body = markdown_body(path)
    anchors = set(re.findall(r'<a\s+(?:name|id)=["\']([^"\']+)["\']', body))
    headings = Counter()
    for line in body.splitlines():
        match = re.match(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?$", line)
        if not match:
            continue
        heading = re.sub(r"!?\[([^\]]+)\]\([^)]+\)", r"\1", match.group(1))
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        count = headings[slug]
        candidate = f"{slug}-{count}" if count else slug
        while candidate in anchors:
            count += 1
            candidate = f"{slug}-{count}"
        headings[slug] = count + 1
        anchors.add(candidate)
    return anchors


def saga_view_errors(body):
    def table_rows(heading):
        section = re.search(rf"^### {re.escape(heading)}\n(.*?)(?=^#|\Z)", body, re.M | re.S)
        if not section:
            return []
        return [
            [cell.strip() for cell in line.strip("|").split("|")]
            for line in section[1].splitlines() if line.startswith("|")
        ][2:]

    viewpoints = {row[0] for row in table_rows("Спецификации представлений Saga") if len(row) == 3}
    components = table_rows("Реестр компонентов представлений v1")
    valid_statuses = {"Проверено локально", "Требуется стенд", "Только проект"}
    errors = []
    ids = set()
    covered = set()
    for row in components:
        if len(row) != 5:
            errors.append("Saga: malformed view component row")
            continue
        versioned_id, viewpoint, legend, evidence, status = row
        identity = re.fullmatch(r"`(saga-[a-z-]+)@v[1-9][0-9]*`", versioned_id)
        if not identity or identity[1] in ids:
            errors.append(f"Saga: invalid or duplicate component ID {versioned_id}")
        else:
            ids.add(identity[1])
        if viewpoint not in viewpoints:
            errors.append(f"Saga: unknown viewpoint {viewpoint}")
        else:
            covered.add(viewpoint)
        if not legend or not re.fullmatch(r"\[[^\]]+\]\([^\s)]+\)", evidence):
            errors.append(f"Saga: missing legend or evidence link for {versioned_id}")
        if status not in valid_statuses:
            errors.append(f"Saga: unsupported evidence status {status}")
    if not components or not viewpoints:
        errors.append("Saga: missing viewpoints or view component registry")
    for viewpoint in sorted(viewpoints - covered):
        errors.append(f"Saga: viewpoint {viewpoint} has no component")
    return errors


def main() -> int:
    sources = json.loads((ROOT / "00-research/sources.json").read_text())
    source_ids = {record["id"] for record in sources}
    errors = []
    if len(source_ids) != len(sources):
        errors.append("Duplicate source ID")

    concepts = {}
    documents = []
    for directory, subdirectories, files in os.walk(ROOT):
        subdirectories[:] = [name for name in subdirectories if name not in {".git", ".tmp", "node_modules"}]
        documents.extend(Path(directory) / name for name in files if name.endswith(".md"))
    documents.sort()
    for document in documents:
        content = document.read_text()
        label = document.relative_to(ROOT)
        for target in re.findall(r"\]\(([^\s)]+)\)", markdown_body(document)):
            address = urlsplit(target)
            if address.scheme or address.netloc:
                continue
            destination = document.parent / unquote(address.path) if address.path else document
            if not destination.exists():
                errors.append(f"{label}: broken link {target}")
            elif address.fragment and destination.suffix.lower() == ".md":
                if unquote(address.fragment) not in heading_anchors(destination.resolve()):
                    errors.append(f"{label}: missing Markdown anchor {target}")

        if document.name == "SKILL.md" or not content.startswith("---\n"):
            continue
        segments = content.split("---\n", 2)
        if len(segments) != 3:
            errors.append(f"{label}: unterminated front matter")
            continue
        try:
            pairs = [line.split(": ", 1) for line in segments[1].splitlines()]
            metadata = dict(pairs)
            concept_id = metadata["id"]
            if len(metadata) != len(pairs) or REQUIRED - metadata.keys():
                raise ValueError("duplicate or missing field")
            if not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", concept_id):
                raise ValueError("invalid concept ID")
            for name in ("architecture_levels", "quality_attributes", "references", "related"):
                values = json.loads(metadata[name])
                if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
                    raise ValueError(f"{name} must be an array of strings")
                metadata[name] = values
            if concept_id in concepts:
                raise ValueError(f"duplicate concept ID {concept_id}")
            concepts[concept_id] = metadata
        except (ValueError, KeyError) as error:
            errors.append(f"{label}: {error}")

    for concept_id, metadata in concepts.items():
        for missing in sorted(set(metadata["references"]) - source_ids):
            errors.append(f"{concept_id}: unknown source {missing}")
        for missing in sorted(set(metadata["related"]) - concepts.keys()):
            errors.append(f"{concept_id}: unknown concept {missing}")

    saga = ROOT / "31-examples/distributed-system/design-specification.md"
    errors.extend(saga_view_errors(markdown_body(saga)))

    if errors:
        print("\n".join(errors))
        return 1
    print(f"Checked {len(documents)} documents, {len(concepts)} concepts, {len(sources)} sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
