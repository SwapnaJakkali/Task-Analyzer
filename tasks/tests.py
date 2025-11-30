from django.test import TestCase
from datetime import date, timedelta
from .scoring import calculate_urgency, score_task

class ScoringTests(TestCase):
    def test_urgency_overdue(self):
        overdue = date.today() - timedelta(days=2)
        self.assertEqual(calculate_urgency(overdue), 15)

    def test_score(self):
        t = {
            'title': 'T',
            'due_date': date.today(),
            'estimated_hours': 2,
            'importance': 5,
            'dependencies': []
        }
        s, _ = score_task(t, {})
        self.assertTrue(s > 0)
