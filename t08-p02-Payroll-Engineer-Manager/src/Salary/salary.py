

class Employee:

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def monthly_pay(self):
        return self.salary

class Engineer(Employee):

    def __init__(self,name,salary,bonus_pct):
        super().__init__(name,salary)
        self.bonus_pct = bonus_pct

    def monthly_pay(self):

        base = super().monthly_pay()

        bonus = base * (self.bonus_pct / 100)

        return base + bonus

class Manager(Employee):

    def __init__(self,name,salary,team_size):
        super().__init__(name,salary)
        self.team_size = team_size

    def monthly_pay(self):
         base = super().monthly_pay()

         team_pay = self.team_size * 2000

         return base + team_pay
    
