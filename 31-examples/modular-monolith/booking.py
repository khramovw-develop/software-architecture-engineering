"""SQLite-backed booking module ingress with atomic capacity and event writes."""


def initialize(db):
    db.executescript("""
        CREATE TABLE capacity (class_id TEXT PRIMARY KEY, remaining INTEGER NOT NULL);
        CREATE TABLE reservation (
            operation_id TEXT PRIMARY KEY, class_id TEXT NOT NULL, customer_id TEXT NOT NULL
        );
        CREATE TABLE outbox (operation_id TEXT PRIMARY KEY, kind TEXT NOT NULL);
    """)


def reserve(db, class_id, customer_id, operation_id):
    db.execute("BEGIN IMMEDIATE")
    with db:
        existing = db.execute(
            "SELECT class_id,customer_id FROM reservation WHERE operation_id=?", (operation_id,)
        ).fetchone()
        if existing is not None:
            if existing != (class_id, customer_id):
                raise ValueError("Operation ID conflicts")
            return True
        changed = db.execute(
            "UPDATE capacity SET remaining=remaining-1 WHERE class_id=? AND remaining>0",
            (class_id,),
        ).rowcount
        if not changed:
            return False
        db.execute("INSERT INTO reservation VALUES (?, ?, ?)", (operation_id, class_id, customer_id))
        db.execute("INSERT INTO outbox VALUES (?, 'ReservationConfirmed')", (operation_id,))
        return True
