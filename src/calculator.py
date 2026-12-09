
class Calculator:
    MAX_INSTRUCTIONS = 4096
    MAX_REGISTERS = 48

    def __init__(self, starting_values, value_limit, register_count=48):
        if not 1 <= register_count <= self.MAX_REGISTERS:
            raise ValueError("Invalid register count")

        if len(starting_values) > register_count:
            raise ValueError("Too many starting values")

        self.value_limit = int(value_limit)
        self.register_count = register_count

        # Fixed-size register bank
        self.registers = [None] * register_count

        for i, value in enumerate(starting_values):
            value = int(value)

            if not 1 <= value <= self.value_limit:
                raise ValueError("Invalid starting value")

            self.registers[i] = value # type: ignore

        self.steps = 0
        self.generated = set(starting_values)

    def execute(self, instruction):
        if self.steps >= self.MAX_INSTRUCTIONS:
            raise ValueError("Instruction limit exceeded")

        if len(instruction) != 4:
            raise ValueError("Instruction must have four elements")

        op, a, b, dest = instruction

        if op not in {"+", "-", "*", "/"}:
            raise ValueError(f"Invalid operator: {op}")

        for index in (a, b, dest):
            if not isinstance(index, int):
                raise ValueError("Register indices must be integers")  # noqa: TRY004
            if not 0 <= index < self.register_count:
                raise ValueError("Register index out of range")

        x = self.registers[a]
        y = self.registers[b]

        if x is None or y is None:
            raise ValueError("Reading an undefined register")

        # Read both operands before writing destination
        if op == "+":
            result = x + y

        elif op == "-":
            result = x - y

        elif op == "*":
            result = x * y

        else:
            if y == 0 or x % y != 0:
                raise ValueError("Division is not exact")
            result = x // y

        if result <= 0:
            raise ValueError("Result must be positive")

        if result > self.value_limit:
            raise ValueError("Value limit exceeded")

        self.registers[dest] = result
        self.generated.add(result)
        self.steps += 1

        return result

    def execute_program(self, program):
        for instruction in program:
            self.execute(instruction)

        return self.registers
