from enum import Enum


class Commands(Enum):
    PUSH = 'PUSH'
    POP = 'POP'
    SWAP = 'SWAP'
    DUP = 'DUP'


class Operands(Enum):
    ADD = '+'
    SUBTRACT = '-'
    DIVIDE = '/'
    MULTIPLY = '*'
