# Skill: Predict Queue After K2 Press with B in BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with the BOTH_RIGHT case, based on color-driven rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Verify they are in the right half (positions 4–6).
3. Apply the BOTH_RIGHT rule: swap adjacent B cards in the right half.
4. Predict the resulting queue.

## Retrieved Lessons
- **BOTH_RIGHT Rule**: When both cards of the key's color are in the right half, they are swapped if adjacent (state-prediction-q10-h14).
- **Color-Specific Swap**: Pressing K2 swaps the two B cards (state-prediction-q10-h04).
- **Position-Driven Rearrangement**: Cards in the same half are swapped based on adjacency (state-prediction-q10-h10).

## Execution Checklist
1. **Locate B cards**: Check positions 4–6 for both B cards.
   - Current queue: B1 (pos 4), B57 (pos 5).
2. **Verify case**: Both B cards are in the right half (positions 4–6).
3. **Apply rule**: Swap adjacent B cards in the right half.
   - Swap B1 (pos 4) and B57 (pos 5).
4. **Predict result**: New queue is [R98, R90, G16, B57, B1, G99].

## Cautions
- Assumes the BOTH_RIGHT rule applies consistently to adjacent cards in the right half.
- If the queue remains unchanged, verify that the rule was correctly applied.
- Current environment feedback always overrides this skill.