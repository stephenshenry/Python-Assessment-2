""" Develop a Net Salary Calculator Program """

HOUSE_ALLOWANCE = 6500      # Ksh, fixed as given in the task sheet
MEDICAL_ALLOWANCE = 5500    # Ksh, fixed as given in the task sheet


def capture_employee_details():
    """a. Capture employee details from the user."""
    print("Enter Employee Details")
    print("-----------------------")
    payroll_number = input("Payroll number: ")
    name = input("Full name: ")
    gender = input("Gender (M/F): ")
    department = input("Department: ")
    basic_salary = float(input("Basic salary (Ksh): "))

    return {
        "payroll_number": payroll_number,
        "name": name,
        "gender": gender,
        "department": department,
        "basic_salary": basic_salary,
    }


def calculate_gross_pay(basic_salary):
    """b. Gross pay = Basic Salary + House Allowance + Medical Allowance."""
    return basic_salary + HOUSE_ALLOWANCE + MEDICAL_ALLOWANCE


def calculate_paye(gross_pay):
    """c. Calculate PAYE using if-elif-else brackets.

    Assumed illustrative bracket thresholds (edit as needed):
        Gross pay <= 15,000            -> 0%
        Gross pay <= 30,000            -> 4%
        Gross pay <= 50,000            -> 5%
        Gross pay >  50,000            -> 6%
    """
    if gross_pay <= 15000:
        rate = 0.00
    elif gross_pay <= 30000:
        rate = 0.04
    elif gross_pay <= 50000:
        rate = 0.05
    else:
        rate = 0.06

    return gross_pay * rate


def calculate_nhif(gross_pay):
    """d. NHIF = 2% of gross pay."""
    return gross_pay * 0.02


def calculate_nssf(basic_salary):
    """d. NSSF = 3% of basic salary."""
    return basic_salary * 0.03


def calculate_net_pay(gross_pay, paye, nhif, nssf):
    """e. Total deductions and net pay."""
    total_deductions = paye + nhif + nssf
    net_pay = gross_pay - total_deductions
    return total_deductions, net_pay


def display_payslip(employee, gross_pay, paye, nhif, nssf,
                     total_deductions, net_pay):
    """f. Display all employee details and the salary breakdown."""
    print()
    print("=========== PAYSLIP ===========")
    print(f"Payroll Number : {employee['payroll_number']}")
    print(f"Name           : {employee['name']}")
    print(f"Gender         : {employee['gender']}")
    print(f"Department     : {employee['department']}")
    print("______________________________________")
    print(f"Basic Salary   : Ksh {employee['basic_salary']:,.2f}")
    print(f"House Allowance: Ksh {HOUSE_ALLOWANCE:,.2f}")
    print(f"Medical Allow. : Ksh {MEDICAL_ALLOWANCE:,.2f}")
    print(f"Gross Pay      : Ksh {gross_pay:,.2f}")
    print("______________________________________")
    print(f"PAYE           : Ksh {paye:,.2f}")
    print(f"NHIF           : Ksh {nhif:,.2f}")
    print(f"NSSF           : Ksh {nssf:,.2f}")
    print(f"Total Deductions: Ksh {total_deductions:,.2f}")
    print("--------------------------------")
    print(f"NET PAY        : Ksh {net_pay:,.2f}")
    print("================================")


def main():
    employee = capture_employee_details()
    gross_pay = calculate_gross_pay(employee["basic_salary"])
    paye = calculate_paye(gross_pay)
    nhif = calculate_nhif(gross_pay)
    nssf = calculate_nssf(employee["basic_salary"])
    total_deductions, net_pay = calculate_net_pay(
        gross_pay, paye, nhif, nssf
    )
    display_payslip(
        employee, gross_pay, paye, nhif, nssf, total_deductions, net_pay
    )


if __name__ == "__main__":
    main()
