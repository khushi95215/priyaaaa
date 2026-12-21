class CompanyUtils:
    company_name = "Greenlike"

    @staticmethod
    def format_emp_id(number):
        # Format employee ID without needing an object
        return f"GL-{number:03d}"

    @staticmethod
    def calculate_bonus(salary, percent):
        # Calculate bonus safely with validation
        try:
            if salary < 0 or percent < 0:
                raise ValueError("Salary and percent must be non-negative.")
            return (salary * percent) / 100
        except (TypeError, ValueError) as e:
            print(f"Error: {e}")
            return 0

    @staticmethod
    def is_valid_email(email):
        # Check if email matches the company domain
        return email.endswith("@greenlike.com")


# Call static methods directly through the class name
emp_id = CompanyUtils.format_emp_id(7)
bonus = CompanyUtils.calculate_bonus(50000, 10)
valid = CompanyUtils.is_valid_email("riya@greenlike.com")

print(f"Company: {CompanyUtils.company_name}")
print(f"Employee ID: {emp_id}")
print(f"Bonus: {bonus}")
print(f"Valid Email: {valid}")