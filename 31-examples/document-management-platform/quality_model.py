"""Small executable models for the document platform's quality scenarios."""

from dataclasses import dataclass
from statistics import quantiles


@dataclass(frozen=True)
class QueueRun:
    completed: int
    backlog: int
    p99_seconds: float | None
    within_60_seconds: int
    cleared_after_seconds: int | None


def simulate_queue(arrival_rate: int, capacity: int, outage: int, duration: int) -> QueueRun:
    """Simulate constant arrivals and FIFO service in one-second time steps."""
    completed = 0
    delays = []
    cleared_after = None
    for second in range(duration):
        arrived = (second + 1) * arrival_rate
        if second < outage:
            continue
        until = min(arrived, completed + capacity)
        delays.extend(second + 1 - event // arrival_rate for event in range(completed, until))
        completed = until
        if completed == arrived and cleared_after is None:
            cleared_after = second + 1 - outage
    return QueueRun(
        completed=completed,
        backlog=duration * arrival_rate - completed,
        p99_seconds=quantiles(delays, n=100, method="inclusive")[98] if len(delays) >= 2 else None,
        within_60_seconds=sum(delay <= 60 for delay in delays),
        cleared_after_seconds=cleared_after,
    )


@dataclass(frozen=True)
class SearchHit:
    document_id: str
    title: str
    snippet: str


def authorized_results(hits, can_read):
    """Build the response only after evaluating every candidate; propagate policy errors."""
    return [hit for hit in hits if can_read(hit.document_id)]


if __name__ == "__main__":
    for name, inputs in (
        ("steady", (20, 60, 0, 1800)),
        ("recovery", (20, 60, 600, 900)),
        ("overload", (20, 19, 0, 900)),
    ):
        print(name, simulate_queue(*inputs))
