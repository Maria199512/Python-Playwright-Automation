from datetime import datetime
import random, string

def generate_employee_data():

    timestmp = datetime.now().strftime("%Y%m%d%H%M%S")

    first_name = f"HRMemp{timestmp}"
    last_name = "Tester"

    return first_name, last_name

def generate_random_employee_data():

    unique_id = ''.join(random.choices(string.digits, k=6))
    first_name = f"Auto{unique_id}"
    last_name = "Tester"
    return first_name, last_name

Employee_testdata = [
    ("John" , "Jithin"),
    ("Jayswald", "John"),
    ("Maria", "Jithin")
]