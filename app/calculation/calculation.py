from app.operation.operations import Add, Subtract, Multiply, Divide


class Calculation:
    def __init__(self, operation, a, b):
        self.operation = operation
        self.a = a
        self.b = b

    def compute(self):
        return self.operation.execute(self.a, self.b)


class CalculationFactory:

    operations = {
        "add": Add,
        "subtract": Subtract,
        "multiply": Multiply,
        "divide": Divide,
    }

    @classmethod
    def create(cls, operation_name, a, b):
        operation_name = operation_name.lower()

        if operation_name not in cls.operations:
            raise ValueError("Invalid operation")

        operation = cls.operations[operation_name]()
        return Calculation(operation, a, b)