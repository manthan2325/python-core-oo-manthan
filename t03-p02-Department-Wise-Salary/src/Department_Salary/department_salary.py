
employees = {
    'Asha': {'dept': 'Eng', 'salary': 80000},
    'Ravi': {'dept': 'HR', 'salary': 50000},
    'Meena': {'dept': 'Eng', 'salary': 90000}
}

for key, value in employees.items():
    if value['dept'] == 'Eng':
        value['salary'] += round(0.1 * value['salary'])


print(employees)