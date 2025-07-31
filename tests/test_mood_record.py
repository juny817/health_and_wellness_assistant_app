import unittest
from datetime import datetime as dt
import tkinter as tk

from app.controller.daily_wellness_log import mood_record
from app.model.daily_wellness_log.mood_record import MoodRecord

from utils import debug_tools
debug_tools.init_logging()
test_logger = debug_tools.test_logger


class TestMoodRecordController(unittest.TestCase):

    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()

        self.date_entry = tk.Entry(self.root)
        self.selected_mood = tk.StringVar(self.root)
        self.label = tk.Label(self.root)
        self.button = tk.Button(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_return_class_data_missing_mood(self):
        print(f"{'='*50} Start test_mood_record.py Unit Test {'='*50}")
        test_logger.info("[TEST] test_return_class_data_missing_mood")

        self.date_entry.insert(0, "2024-07-28")
        self.selected_mood.set("")
        tag_vars = {
            "Calm": tk.BooleanVar(value=True)
        }

        record = mood_record.return_class_data(
            self.date_entry, self.selected_mood, tag_vars
        )

        test_logger.info(
            f"Input: date={self.date_entry.get()}, mood={self.selected_mood.get()}, Record Returned: {record}\n")
        self.assertIsNone(record)

    def test_return_class_data_valid(self):
        test_logger.info("[TEST] test_return_class_data_valid")

        self.date_entry.insert(0, "2024-07-28")
        self.selected_mood.set("Excited")
        tag_vars = {
            "Energetic": tk.BooleanVar(value=True),
            "Anxious": tk.BooleanVar(value=False)
        }

        record = mood_record.return_class_data(
            self.date_entry, self.selected_mood, tag_vars
        )

        test_logger.info(
            f"Input: date={self.date_entry.get()}, mood={self.selected_mood.get()}, tags={[tag for tag, var in tag_vars.items() if var.get()]}, Record Returned: {record}\n")

        self.assertIsInstance(record, MoodRecord)
        self.assertEqual(record.date, "2024-07-28")
        self.assertEqual(record.mood, "Excited")
        self.assertEqual(record.tag, "Energetic")

    def test_validate_input_data_invalid_date(self):
        test_logger.info("[TEST] test_validate_input_data_invalid_date")

        self.date_entry.insert(0, "invalid-date")
        self.selected_mood.set("Sad")

        result = mood_record.validate_input_data(
            self.date_entry, self.selected_mood, self.label, self.button
        )

        test_logger.info(
            f"Input: date={self.date_entry.get()}, mood={self.selected_mood.get()}, Validation Result: {result}\n")

        self.assertFalse(result)

    def test_validate_input_data_valid(self):
        test_logger.info("[TEST] test_validate_input_data_valid")

        self.date_entry.insert(0, dt.today().strftime("%Y-%m-%d"))
        self.selected_mood.set("Happy")

        result = mood_record.validate_input_data(
            self.date_entry, self.selected_mood, self.label, self.button
        )

        test_logger.info(
            f"Input: date={self.date_entry.get()}, mood={self.selected_mood.get()}, Validation Result: {result}")
        self.assertTrue(result)

        print(f"{'='*50} End test_mood_record.py Unit Test {'='*50}\n")


if __name__ == '__main__':
    unittest.main()
