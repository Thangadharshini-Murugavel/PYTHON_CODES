cust_name = input("Enter your name : ")
prev_m_reading = int(input("Previous meter Reading : "))
curr_m_reading = int(input("Current  meter Reading : "))
unit_consumed = prev_m_reading - curr_m_reading
electricity_charge = unit_consumed*6.50
FIXED_CHARGE = 100
final_bill = electricity_charge+FIXED_CHARGE

print()
print("=========================================")
print("            Bill details")
print("=========================================")
print()

print(f"Customer name : {cust_name}")
print(f"Previous meter reading : {prev_m_reading}")
print(f"Current meter reading : {curr_m_reading}")
print(f"Unit consumed : {unit_consumed}")
print(f"Electricity charge : {electricity_charge}")
print("Fixed charge : ",FIXED_CHARGE)
print()
print("Final bill : ",final_bill)
