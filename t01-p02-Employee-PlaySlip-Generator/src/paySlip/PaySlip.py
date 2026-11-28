
# HR Payroll Payslip Generator

# Taking employee details
name = input("Enter employee name: ")
basic = float(input("Enter basic salary: "))
hra_pct = float(input("Enter HRA percentage: "))
pf_pct = float(input("Enter PF percentage: "))

# Calculating HRA
hra = basic * hra_pct / 100

# Calculating gross salary
gross = basic + hra

# Calculating PF (applicable only on basic salary)
pf = basic * pf_pct / 100

# Calculating net pay
net_pay = gross - pf

# Printing payslip
print("\n------ EMPLOYEE PAYSLIP ------")
print(f"Employee : {name}")
print(f"Gross : {gross:.2f}")
print(f"PF : {pf:.2f}")
print(f"Net pay : {net_pay:.2f}")
