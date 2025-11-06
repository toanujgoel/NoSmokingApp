from .user_profile import UserProfile

def tapering_model(user_profile: UserProfile, plan: dict):
    """
    Modifies the plan for a tapering model.
    """
    plan["recommendations"].append("Gradually reduce your daily cigarette intake.")
    plan["recommendations"].append("Practice mindful smoking when you do smoke.")
    return plan

def strict_model(user_profile: UserProfile, plan: dict):
    """
    Modifies the plan for a strict model.
    """
    plan["daily_goals"] = ["Do not smoke any cigarettes today."]
    plan["recommendations"].append("Make it difficult to smoke. Do not carry cigarettes with you.")
    plan["recommendations"].append("If you have an urge to smoke, engage in a high-intensity workout.")
    return plan
