class Member:
    def __init__(self, name, member_id, role):
        self.name = name
        self.member_id = member_id
        self.role = role

    def show_profile(self):
        print(f"ID: {self.member_id} | Name: {self.name} | Role: {self.role}")

m1 = Member("Riya", "GL-101", "Developer")
m1.show_profile()