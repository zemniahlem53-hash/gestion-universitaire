import unittest
from src.student import create_student


class TestCreateStudent(unittest.TestCase):

    def test_create_student_with_valid_data(self):
        student = create_student("Ali Ben Salah", "ali@example.com")
        self.assertEqual(student["name"], "Ali Ben Salah")
        self.assertEqual(student["email"], "ali@example.com")

    def test_name_is_required(self):
        with self.assertRaises(ValueError):
            create_student("", "ali@example.com")

    def test_email_is_required(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "")

    def test_email_is_normalized(self):
        student = create_student("Ali Ben Salah", "  ALI@EXAMPLE.COM  ")
        self.assertEqual(student["email"], "ali@example.com")

    def test_invalid_email_is_rejected(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "invalid-email")

    def test_phone_is_optional(self):
        student = create_student("Ali Ben Salah", "ali@example.com")
        self.assertIsNone(student["phone"])

    def test_phone_is_stored_when_provided(self):
        student = create_student("Ali Ben Salah", "ali@example.com", " 22123456 ")
        self.assertEqual(student["phone"], "22123456")

    def test_empty_phone_becomes_none(self):
        student = create_student("Ali Ben Salah", "ali@example.com", "   ")
        self.assertIsNone(student["phone"])

    def test_invalid_phone_is_rejected(self):
        with self.assertRaises(ValueError):
            create_student("Ali Ben Salah", "ali@example.com", "abc123")

    def test_international_phone_is_accepted(self):
        student = create_student("Ali Ben Salah", "ali@example.com", "+21622123456")
        self.assertEqual(student["phone"], "+21622123456")


if __name__ == "__main__":
    unittest.main()