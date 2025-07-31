import tkinter as tk
import unittest
from unittest.mock import MagicMock, patch
from datetime import datetime


from app.controller.daily_wellness_log import hydration_record
from utils import debug_tools


debug_tools.init_logging()
test_logger = debug_tools.test_logger


class TestHydrationRecordController(unittest.TestCase):

    def setUp(self):
        self.date_entry = MagicMock(spec=tk.Entry)
        self.morning_entry = MagicMock(spec=tk.Entry)
        self.afternoon_entry = MagicMock(spec=tk.Entry)
        self.night_entry = MagicMock(spec=tk.Entry)

        self.label = MagicMock(spec=tk.Label)
        self.button = MagicMock(spec=tk.Button)

    def test_return_class_data_invalid_input(self):
        print(f"{'='*50} Start test_hydration_record.py Unit Test {'='*50}")
        test_logger.info("[TEST] test_return_class_data_invalid_input")

        entries = [self.date_entry, None,
                   self.afternoon_entry, self.night_entry]

        record = hydration_record.return_class_data(entries)

        test_logger.info(
            f"Record Returned: {record}\n")

        self.assertIsNone(record)

    @patch("app.controller.daily_wellness_log.hydration_record.helper")
    def test_return_class_data_valid(self, mock_helper):
        test_logger.info("[TEST] test_return_class_data_valid")

        self.date_entry.get.return_value = "2024-01-01"
        self.morning_entry.get.return_value = "800"
        self.afternoon_entry.get.return_value = "900"
        self.night_entry.get.return_value = "1000"

        mock_helper.normalize_date.side_effect = lambda x: x

        entries = [self.date_entry, self.morning_entry,
                   self.afternoon_entry, self.night_entry]

        record = hydration_record.return_class_data(entries)

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Record Returned: {record}\n")

        self.assertEqual(record.date, "2024-01-01")
        self.assertEqual(record.ttl_hydration, 2700)
        self.assertEqual(record.over_avg, "Above Average")

    @patch("app.controller.daily_wellness_log.hydration_record.helper")
    def test_validate_input_data_non_numeric(self, mock_helper):
        test_logger.info("[TEST] test_validate_input_data_non_numeric")

        mock_helper.show_error.return_value = False
        self.date_entry.get.return_value = "2024-01-01"
        self.morning_entry.get.return_value = "five hundred"
        self.afternoon_entry.get.return_value = "500"
        self.night_entry.get.return_value = "500"

        entries = [self.date_entry, self.morning_entry,
                   self.afternoon_entry, self.night_entry]

        result = hydration_record.validate_input_data(
            entries, self.label, self.button)

        mock_helper.show_error.assert_called_with(
            self.label, self.button, "Enter numbers only for hydration volume")

        _, _, error_msg = mock_helper.show_error.call_args[0]

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Validation Result: {result}, Error Message Shown: {error_msg}\n")

        self.assertFalse(result)

    @patch("app.controller.daily_wellness_log.hydration_record.helper")
    def test_validate_input_data_over_limit(self, mock_helper):
        test_logger.info("[TEST] test_validate_input_data_over_limit")

        mock_helper.show_error.return_value = False
        self.date_entry.get.return_value = "2024-01-01"
        self.morning_entry.get.return_value = "900000"
        self.afternoon_entry.get.return_value = "800000"
        self.night_entry.get.return_value = "50000"

        entries = [self.date_entry, self.morning_entry,
                   self.afternoon_entry, self.night_entry]

        result = hydration_record.validate_input_data(
            entries, self.label, self.button)

        mock_helper.show_error.assert_called_with(
            self.label, self.button, "Maximum hydration volume is 1000000")

        _, _, error_msg = mock_helper.show_error.call_args[0]

        test_logger.info(
            f"Input: {[e.get() for e in entries]}, Validation result: {result}, Error Message Shown: {error_msg}\n")

        self.assertFalse(result)

    @patch("app.controller.daily_wellness_log.hydration_record.setting")
    @patch("app.controller.daily_wellness_log.hydration_record.helper")
    def test_validate_input_data_valid(self, mock_helper, mock_setting):
        test_logger.info("[TEST] test_validate_input_data_valid")

        today = datetime.today().strftime("%Y-%m-%d")
        self.date_entry.get.return_value = today
        self.morning_entry.get.return_value = "800"
        self.afternoon_entry.get.return_value = "1000"
        self.night_entry.get.return_value = "900"

        entries = [self.date_entry, self.morning_entry,
                   self.afternoon_entry, self.night_entry]

        mock_setting.color.return_value = "green"

        result = hydration_record.validate_input_data(
            entries, self.label, self.button)

        test_logger.info(
            f"Inputs: {[e.get() for e in entries]}, Validation Result: {result}")

        self.assertTrue(result)
        self.label.config.assert_called()

        mock_helper.update_add_button_status.assert_called_with(
            self.button, True)

        print(f"{'='*50} End test_hydration_record.py Unit Test {'='*50}\n")


if __name__ == "__main__":
    unittest.main()
