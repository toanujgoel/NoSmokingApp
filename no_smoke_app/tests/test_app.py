import unittest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.user_profile import UserProfile, get_user_profile
from core.ai_agent import generate_plan
from core.models import tapering_model, strict_model
from core.mindfulness import get_mindfulness_suggestion, mindfulness_suggestions
from core.subscription import Subscription, check_subscription, get_cancellation_message, SubscriptionStatus

class TestNoSmokeApp(unittest.TestCase):

    def setUp(self):
        self.user_profile = get_user_profile()
        self.plan = generate_plan(self.user_profile)

    def test_user_profile(self):
        self.assertIsInstance(self.user_profile, UserProfile)
        self.assertEqual(self.user_profile.name, "Test User")
        self.assertEqual(self.user_profile.cigs_per_day, 10)

    def test_generate_plan(self):
        self.assertIn("daily_goals", self.plan)
        self.assertIn("weekly_goals", self.plan)
        self.assertIn("recommendations", self.plan)
        self.assertGreater(len(self.plan["daily_goals"]), 0)

    def test_tapering_model(self):
        tapering_plan = tapering_model(self.user_profile, self.plan.copy())
        self.assertIn("Gradually reduce your daily cigarette intake.", tapering_plan["recommendations"])

    def test_strict_model(self):
        strict_plan = strict_model(self.user_profile, self.plan.copy())
        self.assertEqual(strict_plan["daily_goals"], ["Do not smoke any cigarettes today."])
        self.assertIn("Make it difficult to smoke. Do not carry cigarettes with you.", strict_plan["recommendations"])

    def test_mindfulness_suggestion(self):
        suggestion = get_mindfulness_suggestion()
        self.assertIn(suggestion, mindfulness_suggestions)

    def test_subscription(self):
        free_sub = Subscription("test_user")
        self.assertFalse(check_subscription(free_sub))

        premium_sub = Subscription("test_user")
        premium_sub.status = SubscriptionStatus.PREMIUM
        self.assertTrue(check_subscription(premium_sub))

        self.assertIn("15 rupee/week", get_cancellation_message())

if __name__ == '__main__':
    unittest.main()
