import unittest

from lookup import index, load


class Allocation(unittest.TestCase):
    def test_return_is_not_release(self):
        c17 = load()["AMS-6", "C17"]
        self.assertEqual(c17["earset"], "returned")
        self.assertEqual(c17["occupant"], "Jeff")
        self.assertEqual(c17["seconds_per_customer"], 11)

    def test_audio_exception(self):
        b04 = load()["AMS-6", "B04"]
        self.assertEqual(b04["occupant"], "Bea")
        self.assertEqual(b04["working_channels"], ["left"])

    def test_one_person_per_place(self):
        row = load()["AMS-6", "B04"]
        with self.assertRaises(ValueError):
            index([row, row])

    def test_decommissioned_places_are_skipped(self):
        row = dict(load()["AMS-6", "C17"], status="released")
        self.assertEqual(index([row]), {})
