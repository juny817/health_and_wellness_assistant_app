import tkinter as tk
import unittest
from unittest.mock import patch, mock_open

from utils import helper
from utils import debug_tools

debug_tools.init_logging()
test_logger = debug_tools.test_logger


class TestHelper(unittest.TestCase):

    def setUp(self):
        self.root = tk.Tk()
        self.label = tk.Label(self.root)
        self.button = tk.Button(self.root)
        self.button.config(state="normal")

    def tearDown(self):
        self.root.destroy()

    def test_is_safe_for_json_invalid(self):
        print(f"{'='*50} Start test_helper.py Unit Test {'='*50}\n")
        test_logger.info("[TEST] test_is_safe_for_json_invalid")

        test_input = set([1, 2, 3])
        result = helper.is_safe_for_json(test_input)

        test_logger.info(
            f"Input: {test_input}, Input Type: {type(test_input)}, Result: {result}\n")

        self.assertFalse(result)

    def test_is_safe_for_json_valid(self):
        test_logger.info("[TEST] test_is_safe_for_json_valid")

        result = helper.is_safe_for_json("hello")

        test_logger.info(f"Input: 'hello', Result: {result}\n")

        self.assertTrue(result)

    @patch("builtins.open", new_callable=mock_open, read_data="[]")
    @patch("os.path.exists", return_value=True)
    def test_load_json_existing_file(self, mock_exists, mock_open_file):
        test_logger.info("[TEST] test_load_json_existing_file")

        result = helper.load_json("test.json")

        self.assertEqual(result, [])

        test_logger.info(
            f"Input: {'test.json'}, Result: {result} (Should be empty list)\n")

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists", return_value=False)
    def test_load_json_creates_file(self, mock_exists, mock_open_file):
        test_logger.info("[TEST] test_load_json_creates_file")

        result = helper.load_json("test.json")

        test_logger.info(
            f"Input: {'test.json'}, Result: {result} (Should be empty list)\n")

        mock_open_file.assert_called_with("test.json", "w", encoding="utf-8")
        self.assertEqual(result, [])

    def test_normalize_date_invalid(self):
        test_logger.info("[TEST] test_normalize_date_invalid")

        result = helper.normalize_date("bad-date")

        test_logger.info(f"Input: 'bad-date', Result: {result}\n")

        self.assertEqual(result, "bad-date")

    def test_normalize_date_valid(self):
        test_logger.info("[TEST] test_normalize_date_valid")

        result = helper.normalize_date("2023-1-1")

        test_logger.info(f"Input: '2023-1-1', Result: {result}\n")

        self.assertEqual(result, "2023-01-01")

    def test_normalize_time_invalid(self):
        test_logger.info("[TEST] test_normalize_time_invalid")

        result = helper.normalize_time("bad-time")

        test_logger.info(f"Input: 'bad-time', Result: {result}\n")

        self.assertEqual(result, "bad-time")

    def test_normalize_time_valid(self):
        test_logger.info("[TEST] test_normalize_time_valid")

        result = helper.normalize_time("12:1")

        test_logger.info(f"Input: '12:1', Result: {result}\n")

        self.assertEqual(result, "12:01")

    def test_show_error_sets_label_and_disables_button(self):
        test_logger.info(
            "[TEST] test_show_error_sets_label_and_disables_button")

        result = helper.show_error(self.label, self.button, "Test error")

        test_logger.info(
            f"Input: 'Test error', Label text: {self.label.cget('text')}, fg: {self.label.cget('fg')}, Button state: {self.button.cget('state')}, Return: {result}\n")

        self.assertEqual(self.label.cget("text"), "Test error")
        self.assertIn(self.label.cget("fg").lower(), ["#ff0000", "red"])
        self.assertEqual(self.button.cget("state"), "disabled")
        self.assertFalse(result)

    def test_sort_records_by_date_desc(self):
        test_logger.info("[TEST] test_sort_records_by_date_desc")

        records = [{"date": "2023-01-01"}, {"date": "2024-01-01"}]

        sorted_records = helper.sort_records_by_date_desc(records)

        test_logger.info(
            f"Input: {records}, Input Type: {type(records)}, Sorted: {sorted_records}, Sorted Type: {type(sorted_records)}\n")

        self.assertEqual(sorted_records[0]["date"], "2024-01-01")

    def test_sort_records_by_date_desc_invalid(self):
        test_logger.info("[TEST] test_sort_records_by_date_desc_invalid")

        records = [{"bad_date": "2023"}]

        sorted_records = helper.sort_records_by_date_desc(records)

        test_logger.info(
            f"Input: {records}, Input Type: {type(records)}, Sorted: {sorted_records}, Sorted Type: {type(sorted_records)}\n")

        self.assertEqual(sorted_records, [])

    def test_update_add_button_status_disable(self):
        test_logger.info("[TEST] test_update_add_button_status_disable")

        self.button.config(state="normal")

        helper.update_add_button_status(self.button, False)

        test_logger.info(
            f"Button State: 'normal', Updated Button State: {self.button.cget('state')}\n")

        self.assertEqual(self.button.cget("state"), "disabled")

    def test_update_add_button_status_enable(self):
        test_logger.info("[TEST] test_update_add_button_status_enable")

        self.button.config(state="disabled")

        helper.update_add_button_status(self.button, True)

        test_logger.info(
            f"Button State: 'disabled', Updated Button State: {self.button.cget('state')}")

        self.assertEqual(self.button.cget("state"), "normal")

        print(f"{'='*50} End test_helper.py Unit Test {'='*50}\n")


if __name__ == '__main__':
    unittest.main()
