"""Decision for a notification job after a provider response or lost reply."""

from enum import Enum, auto


class Outcome(Enum):
    ACCEPTED = auto()
    TRANSIENT = auto()
    UNCERTAIN = auto()
    REJECTED = auto()


class NextStep(Enum):
    DONE = auto()
    RETRY = auto()
    RECONCILE = auto()
    FAILED = auto()


def next_step(outcome, *, can_retry, provider_honors_key):
    if outcome is Outcome.ACCEPTED:
        return NextStep.DONE
    if outcome is Outcome.REJECTED:
        return NextStep.FAILED
    if outcome is Outcome.UNCERTAIN and (not provider_honors_key or not can_retry):
        return NextStep.RECONCILE
    return NextStep.RETRY if can_retry else NextStep.FAILED
