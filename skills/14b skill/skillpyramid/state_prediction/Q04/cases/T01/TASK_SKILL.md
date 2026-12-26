# Card Queue Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspected color (R, G, B) and the spatial distribution of the inspected color's cards (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the key's inspected color (K1: R, K2: G, K3: B)
2. Locate both cards of the inspected color in the queue
3. Determine the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on their positions
4. Apply the corresponding rearrangement rule from instance-specific knowledge (e.g., K1/SPLIT: swap positions 4 ↔ 3 and move displaced card to end)

## Retrieved Lessons
- From `state-prediction-q04-h14`: For K1/SPLIT, swap the right R card (position 4) with the card immediately before it (position 3), then move the displaced card (originally in position 3) to the end of the queue
- From `key-color-branch-rearrangement-pattern`: Branch-specific rules depend on key-color combinations and must be applied based on observed patterns in the environment

## Execution Checklist
1. **Identify inspected color** based on key (K1 → R)
2. **Locate both R cards** in the queue:
   - Current queue: [G77, G73, R25, R10, B75, B38]
   - R cards are at positions 3 (R25) and 4 (R10)
3. **Determine branch**: One R card in positions 1-3 (position 3), one in 4-6 (position 4) → SPLIT
4. **Apply rule for K1/SPLIT**:
   - Swap positions 3 ↔ 4 → [G77, G73, R10, R25, B75, B38]
   - Move displaced card (R25, originally at position 3) to end → [G77, G73, R10, B38, B75, R25]

## Cautions
- Rules are instance-specific and may not generalize beyond observed cases
- Unobserved key-branch combinations (e.g., K1/BOTH_RIGHT) require additional data
- Always verify against environment feedback, as assumptions about rules may be incorrect

Current observations and environment feedback always override this skill.