from .user_profile import UserProfile

def generate_plan(user_profile: UserProfile):
    plan = {
        "daily_goals": [],
        "weekly_goals": [],
        "recommendations": []
    }

    # Daily goals
    cigs_per_day = user_profile.cigs_per_day
    if cigs_per_day > 0:
        plan["daily_goals"].append(f"Reduce daily cigarette consumption by 1 cigarette.")

    plan["daily_goals"].append("Practice mindfulness for 10 minutes.")

    # Weekly goals
    plan["weekly_goals"].append("Engage in physical activity at least 3 times a week.")

    # Recommendations
    for trigger in user_profile.triggers:
        if trigger.lower() == "stress":
            plan["recommendations"].append("When you feel stressed, try a 5-minute breathing exercise instead of smoking.")
        elif trigger.lower() == "coffee":
            plan["recommendations"].append("Try drinking tea instead of coffee, as coffee can be a strong trigger for smoking.")

    for habit in user_profile.replaceable_habits:
        plan["recommendations"].append(f"When you feel the urge to smoke, try {habit} instead.")

    return plan
