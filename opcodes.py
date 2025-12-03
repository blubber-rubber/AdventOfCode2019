def add(current_pos, tape):
    n1, n2, n3 = tape[current_pos + 1:current_pos + 4]
    tape[n3] = tape[n1] + tape[n2]

    return current_pos + 4


def multiply(current_pos, tape):
    n1, n2, n3 = tape[current_pos + 1:current_pos + 4]
    tape[n3] = tape[n1] * tape[n2]

    return current_pos + 4


def halt(current_pos, tape):
    return None


OPCODES = {
    1: add,
    2: multiply,
    99: halt
}


class OpcodeError(Exception):

    def __init__(self, code):
        self.message = f'OP-CODE {code} is not implemented'
        super().__init__(self.message)

    def __str__(self):
        return self.message


def get_operation(code):
    if code not in OPCODES:
        raise OpcodeError(code)
    return OPCODES[code]


if __name__ == '__main__':
    print(get_operation(0))
