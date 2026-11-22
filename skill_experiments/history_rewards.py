"""Public reading instructions shared by the four trajectory-learning tasks."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GUIDES = {
    "GB": "gift_box_env/prompts/training_rewards.txt",
    "MR": "meeting_room_env/training_rewards.txt",
    "OL": "onboarding_letter_env/training_rewards.txt",
    "PR": "parallel_review_env/prompts/training_rewards.txt",
}


def reward_guide(instance):
    return (ROOT / GUIDES[instance[:2]]).read_text(encoding="utf-8").strip()
