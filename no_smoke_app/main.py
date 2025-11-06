from core.user_profile import get_user_profile
from core.ai_agent import generate_plan
from core.models import tapering_model, strict_model
from core.mindfulness import get_mindfulness_suggestion
from core.subscription import Subscription, check_subscription, get_cancellation_message

def main():
    print("Welcome to the No Smoke App!")
    user_profile = get_user_profile()

    # In a real application, the user ID would be handled more robustly.
    subscription = Subscription(user_id="test_user")

    if not check_subscription(subscription):
        print("\nYou are currently on the free plan. Upgrade to premium for more features!")

    print("\nThank you for providing your information.")
    print("We are now generating a personalized plan for you...")

    plan = generate_plan(user_profile)

    # In a real application, you would ask the user to select a model.
    # For now, we'll just demonstrate the tapering model.
    model_choice = "tapering"

    if model_choice == "tapering":
        plan = tapering_model(user_profile, plan)
        print("\nApplying the Tapering Model...")
    elif model_choice == "strict":
        plan = strict_model(user_profile, plan)
        print("\nApplying the Strict Model...")

    print("\n--- Your Personalized Plan ---")
    print("\nDaily Goals:")
    for goal in plan["daily_goals"]:
        print(f"- {goal}")

    print("\nWeekly Goals:")
    for goal in plan["weekly_goals"]:
        print(f"- {goal}")

    print("\nRecommendations:")
    for recommendation in plan["recommendations"]:
        print(f"- {recommendation}")

    print("\nMindfulness Suggestion of the Day:")
    print(f"- {get_mindfulness_suggestion()}")

    # Simulate a user canceling their subscription
    print("\n--- Subscription Cancellation ---")
    print(get_cancellation_message())

if __name__ == "__main__":
    main()
