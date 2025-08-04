class Stack:
    def __init__(self):
        self._data = []

    def __repr__(self):
        return f'stack is {str(self._data)}'

    def push(self, number: int) -> None:
        self._data.append(number)

    def pop(self) -> None:
        try:
            self._data.pop()
        except IndexError as e:
            print('ERROR', e)

    def swap(self) -> None:
        try:
            self._data.append(self._data.pop(-2))
        except IndexError as e:
            print('ERROR', e)

    def duplicate(self) -> None:
        try:
            self._data.append(self._data[-1])
        except IndexError as e:
            print('ERROR', e)

    def add(self) -> None:
        # add and splice in result
        try:
            self._data[-2:] = [self._data[-1] + self._data[-2]]
        except IndexError as e:
            print('ERROR', e)

    def subtract(self) -> None:
        try:
            # subtract and splice in result
            self._data[-2:] = [self._data[-1] - self._data[-2]]
        except IndexError as e:
            print('ERROR', e)

    def multiply(self) -> None:
        try:
            # multiply and splice in result
            self._data[-2:] = [self._data[-1] * self._data[-2]]
        except IndexError as e:
            print('ERROR', e)

    def divide(self) -> None:
        try:
            # divide and splice in result
            self._data[-2:] = [self._data[-1] // self._data[-2]]
        except (IndexError, ZeroDivisionError) as e:
            print('ERROR', e)
