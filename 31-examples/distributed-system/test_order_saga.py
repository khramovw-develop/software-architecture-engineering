import unittest

from order_saga import Phase, advance


class OrderSagaTest(unittest.TestCase):
    def test_failure_compensates_then_cancels(self):
        phase, command = advance(Phase.WAITING_FOR_STOCK, "stock_reserved")
        self.assertEqual(command, "reserve_delivery")
        phase, command = advance(phase, "delivery_unavailable")
        self.assertEqual((phase, command), (Phase.RELEASING_STOCK, "release_stock"))
        self.assertEqual(advance(phase, "delivery_unavailable"), (phase, None))
        self.assertEqual(advance(phase, "stock_released"), (Phase.CANCELLED, None))

    def test_delivery_cannot_make_order_ready_before_stock(self):
        phase = Phase.WAITING_FOR_STOCK
        self.assertEqual(advance(phase, "delivery_reserved"), (phase, None))
        phase, _ = advance(phase, "stock_reserved")
        self.assertEqual(advance(phase, "delivery_reserved"), (Phase.READY, None))

    def test_unknown_event_is_reported(self):
        with self.assertRaises(ValueError):
            advance(Phase.WAITING_FOR_STOCK, "unsupported")
