# Predict Blue Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color B) when blue cards are split across halves.

## Possible Strategies
1. Identify the positions of both blue cards (B35 in first half, B95 in second half).
2. Apply the split-case rule for K1: move the rightmost blue card to the left half.
3. Adjust the queue by relocating the right blue card to the left half, preserving other card positions.

## Retrieved Lessons
- **K1 (B) Split Rule**: Move the rightmost blue card to the left half (positions 1–3) as per state-prediction-q02-h09.
- **Consistent Behavior**: The same key and case always use identical rearrangement rules (problem constraints).

## Execution Checklist
- **Verify Split Case**: Confirm blue cards are in positions 1–3 and 4–6 (B35 at position 2, B95 at position 6).
- **Move Right Blue Card**: Transfer B95 (position 6) to the left half (position 1).
- **Adjust Queue**: Reorder the queue to reflect the new position of B95 while maintaining other card placements.

## Cautions
- Ensure the right blue card (B95) is moved to the left half, not swapped with the left blue card (B35).
- Avoid assuming additional swaps or movements beyond the specified rule.
- Validate that the same key-case rule applies consistently across trials.

Current observations and environment feedback always override this skill.