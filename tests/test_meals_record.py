import tkinter as tk
import unittest
from datetime import datetime
from unittest.mock import MagicMock, patch


from app.controller.daily_wellness_log import meals_record
from utils import debug_tools

debug_tools.init_logging()
test_logger = debug_tools.test_logger


class TestMealsRecordController(unittest.TestCase):

    def setUp(self):
        # simulate 5 entries + label + button
        self.date_entry = MagicMock(spec=tk.Entry)
        self.breakfast_entry = MagicMock(spec=tk.Entry)
        self.lunch_entry = MagicMock(spec=tk.Entry)
        self.dinner_entry = MagicMock(spec=tk.Entry)
        self.snack_entry = MagicMock(spec=tk.Entry)

        self.label = MagicMock(spec=tk.Label)
        self.button = MagicMock(spec=tk.Button)

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    @patch("app.controller.daily_wellness_log.meals_record.setting")
    def test_validate_input_valid(self, mock_setting, mock_helper):
        today = datetime.today().strftime("%Y-%m-%d")
        entries = [
            self.date_entry, self.breakfast_entry,
            self.lunch_entry, self.dinner_entry, self.snack_entry
        ]

        # set mock return value
        self.date_entry.get.return_value = today
        self.breakfast_entry.get.return_value = "Egg"
        self.lunch_entry.get.return_value = "Rice"
        self.dinner_entry.get.return_value = "Fish"
        self.snack_entry.get.return_value = "Apple"

        mock_helper.is_safe_for_json.return_value = True
        mock_setting.color.return_value = "black"

        test_logger.info("[TEST] test_validate_input_valid")
        test_logger.info(f"Inputs: {[e.get() for e in entries]}")

        result = meals_record.validate_input_data(
            entries, self.label, self.button)

        test_logger.info(f"Validation result: {result}")
        self.assertTrue(result)
        self.label.config.assert_called()
        mock_helper.update_add_button_status.assert_called_with(
            self.button, True)
        print(f"{'='*50} End test_meals_record.py Unit Test {'='*50}\n")

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    def test_validate_input_missing_required(self, mock_helper):
        mock_helper.show_error.return_value = False
        entries = [
            self.date_entry, self.breakfast_entry,
            self.lunch_entry, self.dinner_entry, self.snack_entry
        ]

        self.date_entry.get.return_value = ""
        self.breakfast_entry.get.return_value = ""
        self.lunch_entry.get.return_value = "Noodles"
        self.dinner_entry.get.return_value = "Soup"
        self.snack_entry.get.return_value = "Fruit"

        test_logger.info("[TEST] test_validate_input_missing_required")

        result = meals_record.validate_input_data(
            entries, self.label, self.button)
        mock_helper.show_error.assert_called()
        self.assertFalse(result)

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    def test_validate_input_invalid_date_format(self, mock_helper):
        mock_helper.show_error.return_value = False
        self.date_entry.get.return_value = "20-01-2024"
        self.breakfast_entry.get.return_value = "Bread"
        self.lunch_entry.get.return_value = "Noodles"
        self.dinner_entry.get.return_value = "Chicken"
        self.snack_entry.get.return_value = "Chips"

        entries = [
            self.date_entry, self.breakfast_entry,
            self.lunch_entry, self.dinner_entry, self.snack_entry
        ]

        mock_helper.is_safe_for_json.return_value = True

        test_logger.info("[TEST] test_validate_input_invalid_date_format")

        result = meals_record.validate_input_data(
            entries, self.label, self.button)
        mock_helper.show_error.assert_called_with(
            self.label, self.button, "Invalid date! Use YYYY-MM-DD")
        self.assertFalse(result)

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    def test_check_write_data_valid(self, mock_helper):
        self.date_entry.get.return_value = "2024-01-01"
        self.breakfast_entry.get.return_value = "egg"
        self.lunch_entry.get.return_value = "rice"
        self.dinner_entry.get.return_value = "fish"
        self.snack_entry.get.return_value = "chips"

        entries = [
            self.date_entry, self.breakfast_entry,
            self.lunch_entry, self.dinner_entry, self.snack_entry
        ]

        mock_helper.normalize_date.return_value = "2024-01-01"

        test_logger.info("[TEST] test_check_write_data_valid")
        test_logger.info(f"Raw entries: {[e.get() for e in entries]}")

        record = meals_record.check_write_data(entries)

        self.assertIsNotNone(record)
        self.assertEqual(record.date, "2024-01-01")
        self.assertEqual(record.breakfast, "Egg")
        self.assertEqual(record.lunch, "Rice")
        self.assertEqual(record.dinner, "Fish")
        self.assertEqual(record.snack, "Chips")

    def test_check_write_data_incomplete(self):
        print(f"{'='*50} Start test_meals_record.py Unit Test {'='*50}")
        entries = [self.date_entry, None, self.lunch_entry,
                   self.dinner_entry, self.snack_entry]
        test_logger.info("[TEST] test_check_write_data_incomplete")

        record = meals_record.check_write_data(entries)
        self.assertIsNone(record)


if __name__ == '__main__':
    unittest.main()
