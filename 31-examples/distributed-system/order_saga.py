"""Pure state transition for a sequential reservation saga."""

from enum import Enum, auto


class Phase(Enum):
    WAITING_FOR_STOCK = auto()
    WAITING_FOR_DELIVERY = auto()
    RELEASING_STOCK = auto()
    READY = auto()
    CANCELLED = auto()


TRANSITIONS = {
    (Phase.WAITING_FOR_STOCK, "stock_reserved"): (Phase.WAITING_FOR_DELIVERY, "reserve_delivery"),
    (Phase.WAITING_FOR_STOCK, "stock_unavailable"): (Phase.CANCELLED, None),
    (Phase.WAITING_FOR_DELIVERY, "delivery_reserved"): (Phase.READY, None),
    (Phase.WAITING_FOR_DELIVERY, "delivery_unavailable"): (Phase.RELEASING_STOCK, "release_stock"),
    (Phase.RELEASING_STOCK, "stock_released"): (Phase.CANCELLED, None),
}

RECOGNIZED = {event for _, event in TRANSITIONS}


def advance(phase, event):
    if event not in RECOGNIZED:
        raise ValueError("Unsupported event")
    return TRANSITIONS.get((phase, event), (phase, None))
