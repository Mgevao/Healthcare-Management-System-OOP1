import unittest
from models.people import Patient, Doctor, Receptionist, profile_summary

class OOPModelTests(unittest.TestCase):
    def test_inheritance_and_super(self):
        p = Patient("Aminata", "Kamara", "PT-100")
        self.assertEqual(p.full_name, "Aminata Kamara")
        self.assertEqual(p.get_profile_type(), "Patient")
    def test_encapsulation_property(self):
        p = Patient("Aminata", "Kamara", "PT-100")
        p.phone = "076000000"
        self.assertEqual(p.phone, "076000000")
    def test_polymorphism_and_dict_list(self):
        people = [Patient("A", "B", "PT-1"), Doctor("C", "D", "DR-1", "General Practice"), Receptionist("E", "F", "ST-1")]
        result = profile_summary(people)
        self.assertEqual([x["type"] for x in result], ["Patient", "Doctor", "Receptionist"])

if __name__ == "__main__":
    unittest.main()
