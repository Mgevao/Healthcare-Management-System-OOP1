from abc import ABC, abstractmethod
from dataclasses import dataclass

class Person(ABC):
    """Abstract base class. Encapsulates personal contact information."""
    def __init__(self, first_name: str, last_name: str, phone: str = ""):
        self.first_name = first_name
        self.last_name = last_name
        self._phone = phone

    @property
    def phone(self) -> str:
        return self._phone

    @phone.setter
    def phone(self, value: str) -> None:
        if value is None:
            raise ValueError("Phone cannot be None")
        self._phone = str(value).strip()

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()

    @abstractmethod
    def get_profile_type(self) -> str:
        """Return the specific profile type."""

class Patient(Person):
    def __init__(self, first_name: str, last_name: str, patient_no: str, phone: str = ""):
        super().__init__(first_name, last_name, phone)
        self.patient_no = patient_no

    def get_profile_type(self) -> str:
        return "Patient"

class Employee(Person):
    """Second inheritance branch for healthcare employees."""
    def __init__(self, first_name: str, last_name: str, staff_no: str, phone: str = ""):
        super().__init__(first_name, last_name, phone)
        self.staff_no = staff_no

    @abstractmethod
    def get_responsibility(self) -> str:
        pass

    def get_profile_type(self) -> str:
        return "Employee"

class Doctor(Employee):
    def __init__(self, first_name: str, last_name: str, staff_no: str, specialty: str, phone: str = ""):
        super().__init__(first_name, last_name, staff_no, phone)
        self.specialty = specialty

    def get_profile_type(self) -> str:
        return "Doctor"  # overriding

    def get_responsibility(self) -> str:
        return f"Provides care in {self.specialty}"

class Receptionist(Employee):
    def get_profile_type(self) -> str:
        return "Receptionist"  # overriding

    def get_responsibility(self) -> str:
        return "Manages appointments and reception records"

def profile_summary(people: list[Person]) -> list[dict[str, str]]:
    """Polymorphism + list/dictionary data structures."""
    return [{"name": person.full_name, "type": person.get_profile_type()} for person in people]
