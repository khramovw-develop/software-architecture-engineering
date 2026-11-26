import unittest

from budget import Budget, Money


class BudgetTest(unittest.TestCase):
    def test_reservation_preserves_limit_and_supports_repeat(self):
        budget = Budget(Money("NOK", 100)).reserve("a", Money("NOK", 70))
        self.assertIs(budget.reserve("a", Money("NOK", 70)), budget)
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            budget.reserve("b", Money("NOK", 40))
        self.assertEqual(len(budget.reservations), 1)

    def test_reused_operation_cannot_change_amount(self):
        budget = Budget(Money("NOK", 100)).reserve("a", Money("NOK", 70))
        with self.assertRaisesRegex(ValueError, "conflicts"):
            budget.reserve("a", Money("NOK", 60))

    def test_rejects_wrong_currency(self):
        with self.assertRaisesRegex(ValueError, "Invalid"):
            Budget(Money("NOK", 100)).reserve("a", Money("EUR", 1))
