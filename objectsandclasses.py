class Patient:
    
    hospital = "City Hospital"

    def details(self):
        print(f"{self.name} {self.age} {self.ailment}")


patient1 = Patient()
patient2 = Patient()
patient3 = Patient()


patient1.name = "Samuel"
patient1.age = 21
patient1.ailment = "Flu"

patient2.name = "Gloria"
patient2.age = 22
patient2.ailment = "Migraine"

patient3.name = "Njuguna"
patient3.age = 23
patient3.ailment = "Sprained ankle"


print(patient1.name)
patient1.details()

print(patient2.name)
patient2.details()

print(patient3.name)
patient3.details()
