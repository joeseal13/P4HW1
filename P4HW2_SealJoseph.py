# Joseph Seal
# 04/14/2026
# P4HW2
# This program calculates pay for multiple employees, including overtime pay,
# regular pay, gross pay, and totals for all employees entered.

"""
Pseudocode / Algorithm

1. Set totals for overtime pay, regular pay, gross pay, and employee count to 0.
2. Ask the user to enter an employee name.
3. While the employee name is not "Done":
    a. Ask for number of hours worked.
    b. Ask for employee pay rate.
    c. If hours worked is greater than 40:
        - Calculate overtime hours.
        - Calculate regular hours.
      Otherwise:
        - Overtime hours is 0.
        - All hours are regular hours.
    d. Calculate overtime pay.
    e. Calculate regular pay.
    f. Calculate gross pay.
    g. Add overtime pay, regular pay, and gross pay to running totals.
    h. Add 1 to employee count.
    i. Display employee pay information.
    j. Ask for another employee name or "Done" to stop.
4. After the loop ends, display:
    - Total number of employees entered
    - Total overtime pay
    - Total regular pay
    - Total gross pay
"""

# Initialize totals
total_overtime_pay = 0
total_regular_pay = 0
total_gross_pay = 0
employee_count = 0

# Ask for first employee name
employee_name = input("Enter employee's name or \"Done\" to terminate: ")

# Sentinel-controlled loop
while employee_name != "Done":
    hours_worked = float(input("How many hours did " + employee_name + " work? "))
    pay_rate = float(input("What is " + employee_name + "'s pay rate? "))

    # Calculate regular and overtime hours
    if hours_worked > 40:
        overtime_hours = hours_worked - 40
        regular_hours = 40
    else:
        overtime_hours = 0
        regular_hours = hours_worked

    # Calculate pay
    overtime_pay = overtime_hours * (pay_rate * 1.5)
    regular_pay = regular_hours * pay_rate
    gross_pay = regular_pay + overtime_pay

    # Add to totals
    total_overtime_pay = total_overtime_pay + overtime_pay
    total_regular_pay = total_regular_pay + regular_pay
    total_gross_pay = total_gross_pay + gross_pay
    employee_count = employee_count + 1

    # Display employee results
    print()
    print("Employee name:  ", employee_name)
    print()
    print("Hours Worked    Pay Rate    OverTime    OverTime Pay    RegHour Pay    Gross Pay")
    print("-----------------------------------------------------------------------------------")
    print(format(hours_worked, ".1f"), "          ",
          format(pay_rate, ".2f"), "       ",
          format(overtime_hours, ".1f"), "         ",
          format(overtime_pay, ".2f"), "          ",
          format(regular_pay, ".2f"), "         ",
          format(gross_pay, ".2f"))
    print()

    # Ask for next employee
    employee_name = input("Enter employee's name or \"Done\" to terminate: ")

# Display final totals
print()
print("Total number of employees entered:", employee_count)
print("Total amount paid for overtime: $", format(total_overtime_pay, ".2f"), sep="")
print("Total amount paid for regular hours: $", format(total_regular_pay, ".2f"), sep="")
print("Total amount paid in gross: $", format(total_gross_pay, ".2f"), sep="")
