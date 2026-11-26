"""Executable state transition for a document's derived search entry."""

from dataclasses import dataclass


@dataclass(frozen=True)
class IndexEntry:
    revision: int
    title: str | None


def apply_revision(current: IndexEntry | None, incoming: IndexEntry) -> IndexEntry:
    if current is None or incoming.revision > current.revision:
        return incoming
    if incoming.revision == current.revision and incoming != current:
        raise ValueError("Conflicting data for the same document revision")
    return current
