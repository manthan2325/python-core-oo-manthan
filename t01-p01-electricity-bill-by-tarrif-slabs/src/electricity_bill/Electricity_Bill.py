units = int(input("Units consumed: "))

if units < 0:
    print("Invalid input! Units cannot be negative.")

elif units <= 100:
    energy_charge = 0

elif units <= 200:
    energy_charge = (units - 100) * 2.50

else:
    energy_charge = (100 * 2.50) + (units - 200) * 4.00

if units >= 0:
    fixed_charge = 50.00
    total_payable = energy_charge + fixed_charge

    print("Units:", units)
    print("Energy charge: {:.2f}".format(energy_charge))
    print("Fixed charge: {:.2f}".format(fixed_charge))
    print("Total payable: {:.2f}".format(total_payable))