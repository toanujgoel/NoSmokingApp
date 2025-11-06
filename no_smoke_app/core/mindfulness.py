import random

mindfulness_suggestions = [
    "Take a moment to focus on your breath. Notice the sensation of the air entering and leaving your body.",
    "Pay attention to the sounds around you. What do you hear? Try to identify each sound without judgment.",
    "When you have an urge to smoke, acknowledge it without judgment. Simply notice the feeling and let it pass.",
    "Practice a 5-minute body scan meditation. Bring your attention to each part of your body, from your toes to your head.",
    "Go for a mindful walk. Pay attention to the sensation of your feet on the ground and the movement of your body."
]

def get_mindfulness_suggestion():
    """
    Returns a random mindfulness suggestion.
    """
    return random.choice(mindfulness_suggestions)
