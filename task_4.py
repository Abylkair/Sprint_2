class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, rest_days, email):
        hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours, rest_days):
        email = f'{str.lower(name)}@email.com'
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, hourly_payment):
        cls.hourly_payment = hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment

emp1 = EmployeeSalary.get_hours(
    name="Abylkair", 
    rest_days=3, 
    email="get_light2001@gmail.com"
)
emp2 = EmployeeSalary.get_email(
    name="Moldier", 
    hours=25, 
    rest_days=3
)

print(f'Часы {emp1.name}: {emp1.hours}')
print(f'Почта {emp2.name}: {emp2.email}')

print("Расчёт зарплаты:")
print(emp1.name, emp1.salary())
print(emp2.name, emp2.salary())

print("Изменение почасовой ставки:")
EmployeeSalary.set_hourly_payment(450)
print(emp1.name, emp1.salary())
print(emp2.name, emp2.salary())
