from enum import Enum

class SubscriptionStatus(Enum):
    FREE = "free"
    PREMIUM = "premium"
    CANCELED = "canceled"

class Subscription:
    def __init__(self, user_id):
        self.user_id = user_id
        # In a real application, you would fetch this from a database.
        self.status = SubscriptionStatus.FREE

def check_subscription(subscription: Subscription):
    """
    Checks the user's subscription status.
    """
    if subscription.status == SubscriptionStatus.PREMIUM:
        return True
    return False

def get_cancellation_message():
    """
    Returns the message to display when a user cancels their subscription.
    """
    return "It feels heavy to you to pay 15 rupee/week for this app. Imagine the same money wasted on each cigarette, which is also harmful to your health."
