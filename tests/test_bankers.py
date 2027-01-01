import unittest
from algorithms.bankers import BankersAlgorithm


class TestBankersAlgorithm(unittest.TestCase):
    def setUp(self) -> None:
        self.banker = BankersAlgorithm()
        self.total = [10, 5, 7]
        self.allocation = [
            [1, 0, 1],
            [2, 1, 0],
            [1, 1, 2],
        ]
        self.max_need = [
            [3, 2, 2],
            [4, 2, 1],
            [3, 3, 3],
        ]

    def test_validate_state_valid(self) -> None:
        result = self.banker.validate_state(self.total, self.allocation, self.max_need)
        self.assertTrue(result.is_valid)

    def test_validate_state_allocation_exceeds_max(self) -> None:
        bad_alloc = [
            [5, 0, 1],  # يتجاوز max_need[0]
            [2, 1, 0],
            [1, 1, 2],
        ]
        result = self.banker.validate_state(self.total, bad_alloc, self.max_need)
        self.assertFalse(result.is_valid)

    def test_validate_state_total_exceeded(self) -> None:
        small_total = [3, 5, 7]
        result = self.banker.validate_state(small_total, self.allocation, self.max_need)
        self.assertFalse(result.is_valid)

    def test_safety_safe_state(self) -> None:
        is_safe, seq = self.banker.check_safety(self.total, self.allocation, self.max_need)
        self.assertTrue(is_safe)
        self.assertEqual(seq, [0, 1, 2])

    def test_safety_unsafe_state(self) -> None:
        unsafe_alloc = [
            [3, 2, 2],
            [4, 2, 1],
            [3, 3, 3],
        ]
        unsafe_total = [10, 6, 6]
        is_safe, seq = self.banker.check_safety(unsafe_total, unsafe_alloc, self.max_need)
        self.assertFalse(is_safe)
        self.assertIsNone(seq)

    def test_request_approved(self) -> None:
        approved, _, seq = self.banker.check_request(
            self.total, self.allocation, self.max_need, process_id=0, request=[1, 0, 0]
        )
        self.assertTrue(approved)
        self.assertIsNotNone(seq)

    def test_request_exceeds_need(self) -> None:
        approved, _, seq = self.banker.check_request(
            self.total, self.allocation, self.max_need, process_id=0, request=[5, 0, 0]
        )
        self.assertFalse(approved)
        self.assertIsNone(seq)

    def test_request_exceeds_available(self) -> None:
        approved, _, seq = self.banker.check_request(
            self.total, self.allocation, self.max_need, process_id=0, request=[9, 0, 0]
        )
        self.assertFalse(approved)
        self.assertIsNone(seq)

    def test_request_invalid_process_id(self) -> None:
        approved, _, seq = self.banker.check_request(
            self.total, self.allocation, self.max_need, process_id=99, request=[0, 0, 0]
        )
        self.assertFalse(approved)
        self.assertIsNone(seq)


if __name__ == "__main__":
    unittest.main()
