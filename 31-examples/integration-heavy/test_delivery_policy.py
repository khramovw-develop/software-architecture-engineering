import unittest

from delivery_policy import NextStep, Outcome, next_step


class DeliveryPolicyTest(unittest.TestCase):
    def test_uncertain_outcome_requires_live_deduplication_contract_for_retry(self):
        self.assertEqual(
            next_step(Outcome.UNCERTAIN, can_retry=True, provider_honors_key=False),
            NextStep.RECONCILE,
        )
        self.assertEqual(
            next_step(Outcome.UNCERTAIN, can_retry=True, provider_honors_key=True),
            NextStep.RETRY,
        )

    def test_expired_uncertain_outcome_requires_reconciliation(self):
        self.assertEqual(
            next_step(Outcome.UNCERTAIN, can_retry=False, provider_honors_key=True),
            NextStep.RECONCILE,
        )

    def test_rejected_request_is_terminal(self):
        self.assertEqual(
            next_step(Outcome.REJECTED, can_retry=True, provider_honors_key=True),
            NextStep.FAILED,
        )
