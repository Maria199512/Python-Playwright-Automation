from datetime import datetime


def generate_employee_data():

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    first_name = f"Auto{timestamp}"
    last_name = "Tester"

    return first_name, last_name