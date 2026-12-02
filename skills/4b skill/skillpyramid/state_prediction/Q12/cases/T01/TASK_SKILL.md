# Predict Queue After K3 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with a SPLIT positional case, applying the rearrangement rules for color-specific key presses.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Determine if they are split (one in left half, one in right half).
3. Apply the SPLIT case rule for K3: swap the left card to the end of the queue and the right card to the front.

## Retrieved Lessons
- **Color-specific key-driven rearrangement**: For SPLIT case, swap the left card to the end and the right card to the front.
- **State-prediction-q12-h20**: SPLIT case involves swapping the first-half card with the first position and the second-half card with the last position.

## Execution Checklist
- **Identify R cards**: Check positions 1–6 for both R cards (R98 and R38 in the current queue).
- **Verify positions**: R98 is in position 1 (left half), R38 is in position 6 (right half) → SPLIT case.
- **Apply SPLIT rule**: Move R98 (left card) to position 6, R38 (right card) to position 1.
- **Modify queue**: Rearrange the queue to [R38, B62, G1, G51, B54, R98].

## Cautions
- Assumes consistent rearrangement rules for K3/R/SPLIT combinations.
- Valid only for SPLIT case with K3/R; other cases may require different rules.
- Current observations and environment feedback always override this skill.