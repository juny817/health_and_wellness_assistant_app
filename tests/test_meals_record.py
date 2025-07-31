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

    def test_return_class_data_incomplete(self):
        print(f"{'='*50} Start test_meals_record.py Unit Test {'='*50}")
        test_logger.info("[TEST] test_return_class_data_incomplete")

        entries = [self.date_entry, None, self.lunch_entry,
                   self.dinner_entry, self.snack_entry]

        record = meals_record.return_class_data(entries)
        self.assertIsNone(record)

        test_logger.info(f"Record Returned: {record}\n")

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    def test_return_class_data_valid(self, mock_helper):
        test_logger.info("[TEST] test_return_class_data_valid")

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

        record = meals_record.return_class_data(entries)

        self.assertIsNotNone(record)
        self.assertEqual(record.date, "2024-01-01")
        self.assertEqual(record.breakfast, "Egg")
        self.assertEqual(record.lunch, "Rice")
        self.assertEqual(record.dinner, "Fish")
        self.assertEqual(record.snack, "Chips")

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Record Returned: {record}\n")

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    def test_validate_input_data_invalid_date_format(self, mock_helper):
        test_logger.info("[TEST] test_validate_input_data_invalid_date_format")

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

        result = meals_record.validate_input_data(
            entries, self.label, self.button)

        mock_helper.show_error.assert_called_with(
            self.label, self.button, "Invalid date! Use YYYY-MM-DD")

        _, _, error_msg = mock_helper.show_error.call_args[0]

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Validation Result: {result}, Error Message Shown: {error_msg}\n")

        self.assertFalse(result)

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    def test_validate_input_data_missing_required(self, mock_helper):
        test_logger.info("[TEST] test_validate_input_data_missing_required")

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

        result = meals_record.validate_input_data(
            entries, self.label, self.button)

        mock_helper.show_error.assert_called()

        _, _, error_msg = mock_helper.show_error.call_args[0]

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Validation Result: {result}, Error Message Shown: {error_msg}\n")

        self.assertFalse(result)

    @patch("app.controller.daily_wellness_log.meals_record.helper")
    @patch("app.controller.daily_wellness_log.meals_record.setting")
    def test_validate_input_data_valid(self, mock_setting, mock_helper):
        test_logger.info("[TEST] test_validate_input_data_valid")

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

        result = meals_record.validate_input_data(
            entries, self.label, self.button)

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Validation Result: {result}")

        self.assertTrue(result)
        self.label.config.assert_called()

        mock_helper.update_add_button_status.assert_called_with(
            self.button, True)

        print(f"{'='*50} End test_meals_record.py Unit Test {'='*50}\n")


if __name__ == '__main__':
    unittest.main()
