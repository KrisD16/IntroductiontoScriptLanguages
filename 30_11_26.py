# class Parent:
#     def __init__(self, data):
#         self.data = data

#     def method1(self):
#         ...

# class Child(Parent):
#     def __init__(self, data, child_data):
#         super().__init__(data)
#         self.child_data = child_data


class ElectricalElement:
    def __init__(self, symbol):
        self.symbol = symbol


class Resistor(ElectricalElement):
    def __init__(self, symbol, resistance):
        super().__init__(symbol)
        self.resistance = resistance


class Scheme:
    def __init__(self, electricElements=[]):
        self.electricElements = electricElements

    def equivalent_resistance_series(self):
        return sum(self.electricElements)


def workflow():  # Needs to be done by using all three classes
    n = int(input("Enter the number of electrical elements: "))
    values = []
    for i in range(n):
        values.append(int(input(f"Enter the resistance for element #{i + 1}: ")))
    result = Scheme(values)
    return result.equivalent_resistance_series()


total = workflow()
print("The equvalent resistance for the series resistors is: {}".format(total))
