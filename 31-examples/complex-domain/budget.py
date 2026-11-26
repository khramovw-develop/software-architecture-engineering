"""Pure transition for reserving funds within a single budget."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    currency: str
    minor_units: int


@dataclass(frozen=True)
class Reservation:
    operation_id: str
    amount: Money


@dataclass(frozen=True)
class Budget:
    limit: Money
    reservations: tuple[Reservation, ...] = ()

    def reserve(self, operation_id: str, amount: Money) -> "Budget":
        if not operation_id or amount.currency != self.limit.currency or amount.minor_units <= 0:
            raise ValueError("Invalid reservation")
        for reservation in self.reservations:
            if reservation.operation_id == operation_id:
                if reservation.amount != amount:
                    raise ValueError("Operation ID conflicts with a previous reservation")
                return self
        reserved = sum(reservation.amount.minor_units for reservation in self.reservations)
        if reserved + amount.minor_units > self.limit.minor_units:
            raise ValueError("Insufficient budget")
        return Budget(self.limit, (*self.reservations, Reservation(operation_id, amount)))
