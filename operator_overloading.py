class Marks:
    def __init__(self, marks):
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks
    def __eq__(self, other):
        return self.marks ==other.marks

m1 = Marks(55)
m2 = Marks(55)

total = m1 + m2

print("Total Marks:", total)
print(m1 == m2)
