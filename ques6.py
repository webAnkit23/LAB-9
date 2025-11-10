from datetime import datetime

def calculate_employee_stats(employees: dict) -> dict:

    today = datetime.today()
    updated_employees = {}

    for name, details in employees.items():
        dob = datetime.strptime(details["dob"], "%Y-%m-%d")
        doj = datetime.strptime(details["doj"], "%Y-%m-%d")

    
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

       
        experience = today.year - doj.year - ((today.month, today.day) < (doj.month, doj.day))

      
        updated_employees[name] = {
            **details,
            "age": age,
            "experience": experience
        }

    return updated_employees


employees = {
    "Ankit": {"dob": "1990-05-12", "designation": "Manager", "doj": "2015-08-01"},
    "arya":   {"dob": "1985-10-30", "designation": "Engineer", "doj": "2010-06-15"}
}

result = calculate_employee_stats(employees)
print(result)
