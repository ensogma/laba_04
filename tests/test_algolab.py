import unittest

from algolab import (
    Stack,
    gcd_iterative,
    gcd_recursive,
    insertion_sort,
    merge_sort,
    quickselect,
    random_dataset,
)


class GcdTests(unittest.TestCase):
    def test_signs_and_zero(self):
        for gcd in (gcd_iterative, gcd_recursive):
            for a, b, expected in (
                (0, 0, 0), (0, -9, 9), (12, 0, 12), (-84, 30, 6),
                (-15, -15, 15), (13, 21, 1),
            ):
                with self.subTest(gcd=gcd, a=a, b=b):
                    self.assertEqual(gcd(a, b), expected)

    def test_invalid_operands(self):
        for gcd in (gcd_iterative, gcd_recursive):
            for args in ((1.5, 2), (0, "4"), (True, 1), (2, None)):
                with self.subTest(gcd=gcd, args=args), self.assertRaises(TypeError):
                    gcd(*args)


class SortingTests(unittest.TestCase):
    def test_values_and_new_list(self):
        for sort in (insertion_sort, merge_sort):
            for values in ([], [1], [-2, 0, 9], [9, 0, -2], [4, -2, 4, 0, -2]):
                with self.subTest(sort=sort, values=values):
                    original = values.copy()
                    result = sort(values)
                    self.assertEqual(result, sorted(original))
                    self.assertIsNot(result, values)
                    self.assertEqual(values, original)

    def test_equal_keys_keep_original_order(self):
        # Равные ключи встречаются по обе стороны границы слияния.
        records = [(2, "c"), (1, "z"), (2, "a"), (1, "b"), (2, "b")]
        expected = [records[i] for i in (1, 3, 0, 2, 4)]
        for sort in (insertion_sort, merge_sort):
            with self.subTest(sort=sort):
                self.assertEqual(sort(records, key=lambda row: row[0]), expected)

    def test_wrong_types(self):
        for sort in (insertion_sort, merge_sort):
            for values, key in (((1, 2), None), ([1, "x"], None), ([], 0)):
                with self.subTest(sort=sort, values=values, key=key), self.assertRaises(TypeError):
                    sort(values, key=key)


class StackTests(unittest.TestCase):
    def test_lifo_and_truth(self):
        stack = Stack()
        self.assertFalse(stack)
        stack.push("first")
        stack.push(None)
        self.assertTrue(stack)
        self.assertIsNone(stack.peek())
        self.assertEqual(len(stack), 2)
        self.assertIsNone(stack.pop())
        self.assertEqual(stack.pop(), "first")
        self.assertEqual(len(stack), 0)
        self.assertFalse(stack)

    def test_empty_operations(self):
        stack = Stack()
        for operation in (stack.pop, stack.peek):
            with self.subTest(operation=operation), self.assertRaises(IndexError):
                operation()


class DatasetTests(unittest.TestCase):
    def test_size_range_and_seed(self):
        self.assertEqual(random_dataset(0, seed=7), [])
        first = random_dataset(100, seed=7)
        self.assertEqual(len(first), 100)
        self.assertTrue(all(-100 <= number <= 100 for number in first))
        random_dataset(10, seed=9)
        self.assertEqual(first, random_dataset(100, seed=7))

    def test_bad_size(self):
        for size, error in ((-1, ValueError), (0.5, TypeError), (True, TypeError)):
            with self.subTest(size=size), self.assertRaises(error):
                random_dataset(size)


class QuickselectTests(unittest.TestCase):
    def test_all_ranks(self):
        for values in ([7], [5] * 8, [-1, 3, -1, 2], random_dataset(50, seed=12)):
            original = values.copy()
            for k, expected in enumerate(sorted(original)):
                with self.subTest(values=values, k=k):
                    self.assertEqual(quickselect(values, k), expected)
            self.assertEqual(values, original)

    def test_key(self):
        words = ["aaa", "x", "bb", "cc"]
        for k, size in enumerate([1, 2, 2, 3]):
            self.assertEqual(len(quickselect(words, k, key=len)), size)

    def test_invalid_rank(self):
        for values, k, error in (
            ([], 0, IndexError), ([1], -1, IndexError), ([1], 1, IndexError),
            ([1], 0.0, TypeError), ([1], False, TypeError),
        ):
            with self.subTest(values=values, k=k), self.assertRaises(error):
                quickselect(values, k)
