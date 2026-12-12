
import unittest

from contact_book import (
    add_contact,
    search_contact,
    update_contact,
    delete_contact
)


class TestContactBook(unittest.TestCase):

    def setUp(self):
        self.contacts = {}

    def test_add_contact(self):
        add_contact(self.contacts, "Abhay", "9876543210")

        self.assertEqual(
            self.contacts["Abhay"],
            "9876543210"
        )

    def test_search_contact(self):
        self.contacts["Abhay"] = "9876543210"

        result = search_contact(self.contacts, "abhay")

        self.assertEqual(result, "9876543210")

    def test_update_contact(self):
        self.contacts["Abhay"] = "9876543210"

        result = update_contact(
            self.contacts,
            "Abhay",
            "9123456780"
        )

        self.assertTrue(result)
        self.assertEqual(
            self.contacts["Abhay"],
            "9123456780"
        )

    def test_delete_contact(self):
        self.contacts["Abhay"] = "9876543210"

        result = delete_contact(self.contacts, "Abhay")

        self.assertTrue(result)
        self.assertNotIn("Abhay", self.contacts)

    def test_duplicate_contact(self):
        self.contacts["Abhay"] = "9876543210"

        with self.assertRaises(ValueError):
            add_contact(
                self.contacts,
                "Abhay",
                "9123456780"
            )

    def test_invalid_phone(self):
        with self.assertRaises(ValueError):
            add_contact(
                self.contacts,
                "Abhay",
                "123"
            )


if __name__ == "__main__":
    unittest.main()
