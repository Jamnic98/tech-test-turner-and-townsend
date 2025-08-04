from unittest import TestCase

from app.stack import Stack


class TestStack(TestCase):
    # commands tests
    def test_push(self):
        example_stack = Stack()
        # push a value onto the stack
        first_int = 1
        example_stack.push(first_int)

        # check the value has been inserted correctly
        self.assertEqual(len(example_stack._data), 1)
        self.assertIs(example_stack._data[-1], first_int)

        # push another value onto the stack
        second_int = 2
        example_stack.push(second_int)

        # check the next value has been inserted correctly
        self.assertEqual(len(example_stack._data), 2)
        self.assertIs(example_stack._data[0], first_int)
        # new value should be at 'top' of stack
        self.assertIs(example_stack._data[-1], second_int)

    def test_pop(self):
        # init test stack
        example_stack = Stack()
        test_data = [1, 2, 3]
        example_stack._data = test_data

        for i, integer in enumerate(test_data):
            example_stack.pop()
            self.assertIs(example_stack._data[-1], test_data[len(test_data) - i - 1])

    def test_empty_pop(self):
        example_stack = Stack()
        example_stack.pop()
        self.assertRaises(IndexError)

    def test_swap(self):
        example_stack = Stack()
        test_data = [1, 2, 3]
        example_stack._data = test_data.copy()
        example_stack.swap()
        self.assertIs(test_data[1], example_stack._data[-1])
        self.assertIs(test_data[2], example_stack._data[-2])

    def test_invalid_swap_too_few_elements(self):
        example_stack = Stack()
        # test empty
        example_stack.swap()
        self.assertRaises(IndexError)

        # test 1 element
        example_stack._data.append(1)
        example_stack.swap()
        self.assertRaises(IndexError)

    def test_duplicate(self):
        example_stack = Stack()
        test_data = [1, 2]
        example_stack._data = test_data.copy()
        example_stack.duplicate()

        self.assertEqual(len(example_stack._data), len(test_data) + 1)
        # self.assertEqual(example_stack._data[-1], example_stack._data[-2])

    def test_empty_duplicate(self):
        example_stack = Stack()
        example_stack.duplicate()
        self.assertRaises(IndexError)

    # operands tests
    def test_add(self):
        example_stack = Stack()
        test_data = [2, 3]
        example_stack._data = test_data.copy()
        example_stack.add()

        self.assertEqual(len(example_stack._data), len(test_data) - 1)
        self.assertEqual(example_stack._data[0], 5)

    def test_add_too_few_elements(self):
        example_stack = Stack()
        # test empty
        example_stack.add()
        self.assertRaises(IndexError)
        # test 1 element
        example_stack._data.append(1)
        example_stack.add()
        self.assertRaises(IndexError)

    def test_subtract(self):
        example_stack = Stack()
        test_data = [-9, -3]
        example_stack._data = test_data.copy()
        example_stack.subtract()

        self.assertEqual(len(example_stack._data), len(test_data) - 1)
        self.assertEqual(example_stack._data[-1], 6)

        example_stack = Stack()
        test_data = [5, 10, 0]
        example_stack._data = test_data.copy()
        example_stack.subtract()

        self.assertEqual(len(example_stack._data), len(test_data) - 1)
        self.assertEqual(example_stack._data[-1], -10)

    def test_subtract_too_few_arguments(self):
        example_stack = Stack()
        # test empty
        example_stack.subtract()
        self.assertRaises(IndexError)
        # test 1 element
        example_stack._data.append(1)
        example_stack.subtract()
        self.assertRaises(IndexError)

    def test_multiply(self):
        example_stack = Stack()
        test_data = [10, 20, 30]
        example_stack._data = test_data.copy()
        example_stack.multiply()

        self.assertEqual(len(example_stack._data), len(test_data) - 1)
        self.assertEqual(example_stack._data[-1], 600)

    def test_multiply_too_few_arguments(self):
        example_stack = Stack()
        # test empty
        example_stack.multiply()
        self.assertRaises(IndexError)
        # test 1 element
        example_stack._data.append(1)
        example_stack.multiply()
        self.assertRaises(IndexError)

    def test_divide(self):
        example_stack = Stack()
        test_data = [1, 2, 4]
        example_stack._data = test_data.copy()
        example_stack.divide()

        # list len should be reduced by one
        self.assertEqual(len(example_stack._data), len(test_data) - 1)

        # last element should be equal to division of last 2 elements or original array (4 / 2 = 2)
        self.assertEqual(example_stack._data[-1], 2)
        # last element is of type int
        self.assertEqual(type(example_stack._data[-1]), int)

    def test_divide_too_few_arguments(self):
        example_stack = Stack()
        # test empty
        example_stack.divide()
        self.assertRaises(IndexError)
        # test 1 element
        example_stack._data.append(1)
        example_stack.divide()
        self.assertRaises(IndexError)

    def test_divide_by_zero(self):
        example_stack = Stack()
        example_stack._data = [1, 0]
        example_stack.divide()
        self.assertRaises(ZeroDivisionError)
