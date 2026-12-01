import subprocess
import sys
import unittest
from itertools import combinations, combinations_with_replacement, repeat
from pathlib import Path

from szn_ai_2027.hajek_martin.task01.solution import solution


TASK_DIR = Path(__file__).resolve().parents[1] / "szn_ai_2027" / "hajek_martin" / "task01"


def largest_group_by_brute_force(numbers):
    digit_sets = [set(str(number)) for number in numbers]
    for size in range(len(numbers), 0, -1):
        for group in combinations(digit_sets, size):
            if all(left & right for left, right in combinations(group, 2)):
                return size
    return 0


class SolutionTests(unittest.TestCase):
    def test_examples_from_assignment(self):
        cases = [
            ([99, 88, 77], 1),
            ([10, 11, 12, 91], 4),
            ([50, 30, 15, 51, 10, 20, 15], 5),
        ]
        for numbers, expected in cases:
            with self.subTest(numbers=numbers):
                self.assertEqual(solution(numbers), expected)

    def test_group_does_not_need_one_shared_digit(self):
        self.assertEqual(solution([12, 23, 13]), 3)

    def test_repeated_values_and_reversed_pairs_count_separately(self):
        self.assertEqual(solution([12, 12, 21, 23, 32, 13, 31]), 7)

    def test_duplicate_digits_do_not_count_a_number_twice(self):
        self.assertEqual(solution([11, 11, 12, 99]), 3)

    def test_iterable_at_input_limits(self):
        for count in (1, 100_000):
            with self.subTest(count=count):
                self.assertEqual(solution(repeat(99, count)), count)

    def test_invalid_input_raises_value_error(self):
        for numbers in ([], [9], [100], [-12], [12.0], ["12"]):
            with self.subTest(numbers=numbers):
                with self.assertRaises(ValueError):
                    solution(numbers)
        with self.assertRaises(ValueError):
            solution(repeat(10, 100_001))

    def test_matches_brute_force_on_small_groups(self):
        values = (10, 11, 12, 13, 20, 22, 23, 30, 31, 33)
        for size in range(1, 6):
            for numbers in combinations_with_replacement(values, size):
                with self.subTest(numbers=numbers):
                    self.assertEqual(solution(numbers), largest_group_by_brute_force(numbers))


class CliTests(unittest.TestCase):
    def run_python(self, *arguments):
        return subprocess.run(
            [sys.executable, "-B", *arguments],
            cwd=TASK_DIR,
            capture_output=True,
            text=True,
            timeout=15,
        )

    def assert_cli_error(self, result):
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)

    def test_cli_prints_only_the_result(self):
        result = self.run_python("solution.py", "10", "11", "12")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "3\n", ""))

    def test_cli_reports_invalid_input_on_stderr(self):
        for arguments in ((), ("12", "x"), ("09",), ("100",), ("-12",), ("1_2",), (" 12",)):
            with self.subTest(arguments=arguments):
                self.assert_cli_error(self.run_python("solution.py", *arguments))

    def test_import_has_no_cli_side_effects(self):
        result = self.run_python("-c", "from solution import solution")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))

    @unittest.skipUnless(sys.platform == "linux", "The assignment targets Linux for large argv.")
    def test_cli_enforces_the_argument_limit(self):
        result = self.run_python("solution.py", *repeat("10", 100_000))
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "100000\n", ""))

        result = self.run_python("solution.py", *repeat("10", 100_001))
        self.assert_cli_error(result)
