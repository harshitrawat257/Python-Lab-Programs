# Program to store employee details and calculate salary

name = input("Enter Employee Name: ")
emp_id = input("Enter Employee ID: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary: "))


DA = 0.92 * basic_salary        
HRA = 0.58 * basic_salary      
TA = 0.30 * basic_salary        
LIC = 500                       


gross_salary = basic_salary + DA + HRA + TA
net_salary = gross_salary - LIC


print("\n--- Employee Salary Details ---")
print("Name:", name)
print("Employee ID:", emp_id)
print("Department:", department)
print("Basic Salary: Rs.", basic_salary)
print("DA (92%): Rs.", DA)
print("HRA (58%): Rs.", HRA)
print("TA (30%): Rs.", TA)
print("LIC Deduction: Rs.", LIC)
print("Gross Salary: Rs.", gross_salary)
print("Net Salary: Rs.", net_salary)
