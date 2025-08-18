# bad code

class Employee:

    def __init__(self, name):
        self.name = name

    def get_name(self):
        print(f"Name: {self.name}")

    def print_time_sheet_report(self):
        # not related to Employee
        pass


class EmployeeBetter:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        print(f"Name: {self.name}")

class TimeSheetReport:
    ...
    def do_work(self):
        pass