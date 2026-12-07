from datetime import date, timedelta
import unittest

from seven_day_label import Reservation, label_night


class BookingLabelTests(unittest.TestCase):
    snapshot = date(2026, 11, 20)
    stay = date(2026, 12, 15)
    complete = date(2026, 11, 27)

    def booking(self, month, day, *, stay=None):
        check_in = self.stay if stay is None else stay
        return Reservation(date(2026, month, day), check_in, check_in + timedelta(days=1))

    def test_last_day_counts(self):
        self.assertEqual(label_night(self.snapshot, self.stay, self.complete, [self.booking(11, 27)]), "positive")

    def test_day_after_window_does_not_count(self):
        self.assertEqual(label_night(self.snapshot, self.stay, date(2026, 11, 28), [self.booking(11, 28)]), "negative")

    def test_incomplete_future_is_unknown(self):
        self.assertEqual(label_night(self.snapshot, self.stay, date(2026, 11, 24), []), "unknown")

    def test_observed_positive_before_end_counts(self):
        observed = date(2026, 11, 24)
        self.assertEqual(label_night(self.snapshot, self.stay, observed, [self.booking(11, 24)]), "positive")

    def test_an_unobserved_future_booking_is_not_available(self):
        observed = date(2026, 11, 24)
        self.assertEqual(label_night(self.snapshot, self.stay, observed, [self.booking(11, 25)]), "unknown")

    def test_noncovering_booking_and_snapshot_day_do_not_count(self):
        records = [self.booking(11, 24, stay=self.stay - timedelta(days=1)), self.booking(11, 20)]
        self.assertEqual(label_night(self.snapshot, self.stay, self.complete, records), "negative")
