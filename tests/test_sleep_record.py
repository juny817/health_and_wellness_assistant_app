import tkinter as tk
import unittest
from datetime import datetime
from unittest.mock import MagicMock, patch

from app.controller.daily_wellness_log import sleep_record
from utils import debug_tools

debug_tools.init_logging()
test_logger = debug_tools.test_logger


class TestSleepRecordController(unittest.TestCase):

    def setUp(self):
        self.bed_entry = MagicMock(spec=tk.Entry)
        self.wake_entry = MagicMock(spec=tk.Entry)
        self.date_entry = MagicMock(spec=tk.Entry)
        self.label = MagicMock(spec=tk.Label)
        self.button = MagicMock(spec=tk.Button)
        self.scale = MagicMock(spec=tk.Scale)

    @patch("app.controller.daily_wellness_log.sleep_record.helper")
    @patch("app.controller.daily_wellness_log.sleep_record.setting")
    def test_calc_sleep_time_valid_input(self, mock_setting, mock_helper):
        # ---------- Setup ----------
        bedtime = "22:30"
        wakeup_time = "06:30"
        date_str = datetime.today().strftime("%Y-%m-%d")

        self.bed_entry.get.return_value = bedtime
        self.wake_entry.get.return_value = wakeup_time
        self.date_entry.get.return_value = date_str

        mock_setting.color.return_value = "black"
        mock_helper.update_add_button_status = MagicMock()

        test_logger.info("[TEST] test_calc_sleep_time_valid_input")
        test_logger.info(
            f"Input: bedtime={bedtime}, wakeup={wakeup_time}, date={date_str}")

        # ---------- Act ----------
        result = sleep_record.calc_sleep_time(
            [self.bed_entry, self.wake_entry, self.date_entry],
            self.label,
            self.button
        )

        # ---------- Assert ----------
        test_logger.info(f"Expected: True, Actual: {result}")
        test_logger.info(f"Sleep Time Saved: {sleep_record.ttl_sleep_time}")

        self.assertTrue(result)
        self.assertEqual(sleep_record.ttl_sleep_time, "8h 0m")
        self.label.config.assert_called()
        mock_helper.update_add_button_status.assert_called_with(
            self.button, True)

    @patch("app.controller.daily_wellness_log.sleep_record.helper")
    def test_calc_sleep_time_invalid_date(self, mock_helper):
        print(
            f"{'='*50} Start test_sleep_record.py Unit Test {'='*50}")
        # ---------- Setup ----------
        bedtime = "22:30"
        wakeup_time = "06:30"
        invalid_date = "3000-01-01"

        self.bed_entry.get.return_value = bedtime
        self.wake_entry.get.return_value = wakeup_time
        self.date_entry.get.return_value = invalid_date

        test_logger.info("[TEST] test_calc_sleep_time_invalid_date")
        test_logger.info(
            f"Input: bedtime={bedtime}, wakeup={wakeup_time}, date={invalid_date}")

        # ---------- Act ----------
        result = sleep_record.calc_sleep_time(
            [self.bed_entry, self.wake_entry, self.date_entry],
            self.label,
            self.button
        )

        # ---------- Assert ----------
        test_logger.info(
            "Expected: show_error with 'Date cannot be in the future!'")
        mock_helper.show_error.assert_called_with(
            self.label, self.button, "Date cannot be in the future!"
        )

    @patch("app.controller.daily_wellness_log.sleep_record.helper")
    def test_check_write_data(self, mock_helper):
        # ---------- Setup ----------
        sleep_record.ttl_sleep_time = "7h 30m"
        date_val = "2024-01-01"
        bed_val = "23:00"
        wake_val = "06:30"
        quality = 4

        self.date_entry.get.return_value = date_val
        self.bed_entry.get.return_value = bed_val
        self.wake_entry.get.return_value = wake_val
        self.scale.get.return_value = quality

        mock_helper.normalize_date.return_value = date_val
        mock_helper.normalize_time.side_effect = lambda x: x

        test_logger.info("[TEST] test_check_write_data")
        test_logger.info(
            f"Input: date={date_val}, bedtime={bed_val}, wakeup={wake_val}, quality={quality}, ttl_sleep_time={sleep_record.ttl_sleep_time}")

        # ---------- Act ----------
        record = sleep_record.check_write_data(
            [self.bed_entry, self.wake_entry, self.date_entry],
            self.scale
        )

        # ---------- Assert ----------
        test_logger.info(f"Record returned: {record}")
        self.assertIsNotNone(record)
        self.assertEqual(record.date, date_val)
        self.assertEqual(record.total_sleep_time, "7h 30m")
        self.assertEqual(record.quality, quality)
        print(f"{'='*50} End test_sleep_record.py Unit Test {'='*50}\n")


if __name__ == '__main__':
    unittest.main()
