"""Public reading instructions shared by the four trajectory-learning tasks."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GUIDES = {
    "GB": "tasks/multi_select/gift-box/source/prompts/training_rewards.txt",
    "MR": "tasks/multi_select/meeting-room/source/training_rewards.txt",
    "OL": "tasks/multi_select/onboarding-letter/source/training_rewards.txt",
    "PR": "tasks/multi_select/supplier-review/source/prompts/training_rewards.txt",
}


def reward_guide(instance):
    return (ROOT / GUIDES[instance[:2]]).read_text(encoding="utf-8").strip()
