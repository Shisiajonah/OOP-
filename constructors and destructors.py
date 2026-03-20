class Patient:

    def __init__(self, name, age, ailment):
        self.name = name
        self.age = age
        self.ailment = ailment
        print(f"Patient record created: {self.name}, age {self.age}, ailment: {self.ailment}")


    def display(self):
        print(f"Patient: {self.name}, Age: {self.age}, Ailment: {self.ailment}")


    def __del__(self):
        print(f"Patient record for {getattr(self, 'name', '<unknown>')} is being removed.")


p1 = Patient("Samuel", 21, "Flu")
p2 = Patient("Gloria", 22, "Migraine")


p1.display()
p2.display()


del p1

print("End of program.")
