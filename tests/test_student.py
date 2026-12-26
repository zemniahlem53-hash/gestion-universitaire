import unittest
from src.student import create_student, search_student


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


class TestSearchStudent(unittest.TestCase):

    def setUp(self):
        self.students = [
            create_student("Ali Ben Salah", "ali@example.com"),
            create_student("Sana Trabelsi", "sana@example.com"),
            create_student("Alia Mansour", "alia@example.com"),
        ]

    def test_search_with_result(self):
        result = search_student(self.students, "Sana")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Sana Trabelsi")

    def test_search_without_result(self):
        result = search_student(self.students, "Karim")
        self.assertEqual(result, [])

    def test_search_is_case_insensitive(self):
        result = search_student(self.students, "TRABELSI")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Sana Trabelsi")

    def test_search_returns_all_matching_students(self):
        result = search_student(self.students, "ali")
        names = [student["name"] for student in result]
        self.assertEqual(names, ["Ali Ben Salah", "Alia Mansour"])


if __name__ == "__main__":
    unittest.main()