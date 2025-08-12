from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def do_work(self):
        pass

class Company(ABC):

    def create_software(self):
        employee_list = self.get_employees()
        for employee in employee_list:
            employee.do_work()

    @abstractmethod
    def get_employees(self) -> list[Employee]:
        pass

class Developer(Employee):
    def do_work(self):
        print("Writing code...")

class Manager(Employee):
    def do_work(self):
        print("Managing the team...")

class Tester(Employee):
    def do_work(self):
        print("Testing the software...")

class SoftwareCompany(Company):
    def get_employees(self) -> list[Employee]:
        return [Developer(), Manager(), Tester()]

software_company = SoftwareCompany()
software_company.create_software()