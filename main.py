from app.stack import Stack

from app.types import Operands, Commands


def main():
    # init stack
    new_stack = Stack()

    # run loop
    while True:
        # await user input
        user_input = input().strip()
        if not user_input:
            break

        # clean and parse user input
        input_data = user_input.strip().split(' ')

        main_operator = input_data[0]
        operand_values = [op.value for op in Operands]
        if main_operator in operand_values:
            if main_operator == Operands.ADD.value:
                new_stack.add()

            if main_operator == Operands.SUBTRACT.value:
                new_stack.subtract()

            if main_operator == Operands.MULTIPLY.value:
                new_stack.multiply()

            if main_operator == Operands.DIVIDE.value:
                new_stack.divide()

        command_values = [cmd.value for cmd in Commands]
        if main_operator in command_values:
            if main_operator == Commands.PUSH.value:
                new_stack.push(int(input_data[1]))

            if main_operator == Commands.POP.value:
                new_stack.pop()

            if main_operator == Commands.SWAP.value:
                new_stack.swap()

            if main_operator == Commands.DUP.value:
                new_stack.duplicate()

        # output the updated stack to console
        print(new_stack)


if __name__ == '__main__':
    main()
