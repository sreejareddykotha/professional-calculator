from app.calculation.calculation import CalculationFactory


class CalculatorApp:

    def __init__(self):
        self.history = []

    def run(self):  # pragma: no cover
        print("Professional Calculator")
        print("Type 'help' for instructions.")

        while True:
            user_input = input(">> ").strip()

            if user_input == "exit":
                print("Goodbye!")
                break

            if user_input == "help":
                self.show_help()
                continue

            if user_input == "history":
                self.show_history()
                continue

            try:
                result = self.process_input(user_input)
                print("Result:", result)
            except Exception as e:
                print("Error:", e)

    def process_input(self, user_input):

        parts = user_input.split()

        # LBYL
        if len(parts) != 3:
            raise ValueError("Use format: operation number1 number2")

        operation_name, num1, num2 = parts

        # EAFP
        try:
            a = float(num1)
            b = float(num2)
        except ValueError:
            raise ValueError("Numbers must be valid")

        calculation = CalculationFactory.create(operation_name, a, b)
        result = calculation.compute()

        self.history.append(f"{operation_name} {a} {b} = {result}")
        return result

    def show_help(self):
        print("Available operations: add subtract multiply divide")
        print("Commands: help history exit")

    def show_history(self):
        if not self.history:
            print("No calculations yet.")
        else:
            for item in self.history:
                print(item)


if __name__ == "__main__":  # pragma: no cover
    CalculatorApp().run()