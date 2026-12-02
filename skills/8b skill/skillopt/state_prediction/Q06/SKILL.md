

## Position-Based Rearrangement
Before selecting a key, identify both cards of its assigned color. Check their positions: if both in 1-3 → BOTH_LEFT; both in 4-6 → BOTH_RIGHT; one in each half → SPLIT. Apply corresponding rearrangement rules only when the position state matches the required pattern.

Prioritize actions that move cards closer to their target positions, starting with cards furthest from their goal locations.

After each action, cross-validate the queue state against the goal to ensure progress toward the target configuration.

## Key Selection
Alternate between K1/K2/K3 to systematically address color pairs, ensuring all color groups are processed while maintaining partial progress between steps
