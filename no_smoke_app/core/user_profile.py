class UserProfile:
    def __init__(self):
        self.name = None
        self.age = None
        self.height = None
        self.weight = None
        self.physical_activities = []
        self.triggers = []
        self.replaceable_habits = []
        self.mindfulness_suggestions = []
        self.content_preferences = []
        self.cigs_per_day = None

def get_user_profile():
    # In a non-interactive environment, we can't use input().
    # For now, we'll use a default user profile.
    user_profile = UserProfile()
    user_profile.name = "Test User"
    user_profile.age = 30
    user_profile.height = 175
    user_profile.weight = 70
    user_profile.cigs_per_day = 10
    user_profile.triggers = ["stress", "coffee"]
    user_profile.physical_activities = ["running", "yoga"]
    user_profile.replaceable_habits = ["chewing gum", "drinking water"]

    return user_profile

if __name__ == '__main__':
    user_profile = get_user_profile()
    print("\\n--- User Profile ---")
    print(f"Name: {user_profile.name}")
    print(f"Age: {user_profile.age}")
    print(f"Height: {user_profile.height} cm")
    print(f"Weight: {user_profile.weight} kg")
    print(f"Cigarettes per day: {user_profile.cigs_per_day}")
    print(f"Triggers: {', '.join(user_profile.triggers)}")
    print(f"Interested Activities: {', '.join(user_profile.physical_activities)}")
    print(f"Replaceable Habits: {', '.join(user_profile.replaceable_habits)}")
