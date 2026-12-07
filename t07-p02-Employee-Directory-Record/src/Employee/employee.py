
"""
Problem: T05-P07 - Employee Directory Record
Author: Manthan Hanchate

Create an Employee class with readable string output
and detailed representation for debugging.
"""


class Employee:

    def __init__(self,emp_id,name,dept,salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def __str__(self):
        return f"Employee ID: {self.emp_id}, Name: {self.name}, Department: {self.dept}, Salary: {self.salary}"

    def __repr__(self):
        return f"Employee(emp_id={self.emp_id}, name='{self.name}', dept='{self.dept}', salary={self.salary})"