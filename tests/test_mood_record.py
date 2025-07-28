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

    def test_validate_input_valid(self):
        self.date_entry.insert(0, dt.today().strftime("%Y-%m-%d"))
        self.selected_mood.set("Happy")

        result = mood_record.validate_input_data(
            self.date_entry, self.selected_mood, self.label, self.button
        )

        test_logger.info("[TEST] test_validate_input_valid")
        test_logger.info(
            f"Inputs: date={self.date_entry.get()}, mood={self.selected_mood.get()}")
        test_logger.info(f"Result: {result}")
        self.assertTrue(result)
        print(f"{'='*50} End test_mood_record.py Unit Test {'='*50}\n")

    def test_validate_input_invalid_date(self):
        self.date_entry.insert(0, "invalid-date")
        self.selected_mood.set("Sad")

        result = mood_record.validate_input_data(
            self.date_entry, self.selected_mood, self.label, self.button
        )

        test_logger.info("[TEST] test_validate_input_invalid_date")
        test_logger.info(
            f"Inputs: date={self.date_entry.get()}, mood={self.selected_mood.get()}")
        test_logger.info(f"Result: {result}")
        self.assertFalse(result)

    def test_check_write_data_valid(self):
        self.date_entry.insert(0, "2024-07-28")
        self.selected_mood.set("Excited")
        tag_vars = {
            "Energetic": tk.BooleanVar(value=True),
            "Anxious": tk.BooleanVar(value=False)
        }

        record = mood_record.check_write_data(
            self.date_entry, self.selected_mood, tag_vars
        )

        test_logger.info("[TEST] test_check_write_data_valid")
        test_logger.info(
            f"Inputs: date={self.date_entry.get()}, mood={self.selected_mood.get()}, tags={[tag for tag, var in tag_vars.items() if var.get()]}")
        test_logger.info(f"Result: {record}")
        self.assertIsInstance(record, MoodRecord)
        self.assertEqual(record.date, "2024-07-28")
        self.assertEqual(record.mood, "Excited")
        self.assertEqual(record.tag, "Energetic")

    def test_check_write_data_missing_mood(self):
        print(f"{'='*50} Start test_mood_record.py Unit Test {'='*50}")
        self.date_entry.insert(0, "2024-07-28")
        self.selected_mood.set("")
        tag_vars = {
            "Calm": tk.BooleanVar(value=True)
        }

        record = mood_record.check_write_data(
            self.date_entry, self.selected_mood, tag_vars
        )

        test_logger.info("[TEST] test_check_write_data_missing_mood")
        test_logger.info(
            f"Inputs: date={self.date_entry.get()}, mood={self.selected_mood.get()}")
        test_logger.info(f"Result: {record}")
        self.assertIsNone(record)


if __name__ == '__main__':
    unittest.main()
