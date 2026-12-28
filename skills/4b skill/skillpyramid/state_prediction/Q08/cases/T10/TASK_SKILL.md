# Color-Position Queue Rearrangement for K1 (G) with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with BOTH_LEFT case, applying color-position-based rearrangement rules.

## Possible Strategies
1. Identify the color (G) and key (K1) associated with the press.
2. Check the positional state of the G cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. Apply the rearrangement rule for K1 and BOTH_LEFT case: swap the two G cards within the left half (positions 1–3) if they are in different positions.

## Retrieved Lessons
- **color-position-queue-rearrangement**: Framework for applying color-position-based rules to achieve target queue configurations.
- **state-prediction-q08-h17**: Specific rules for K1 (G) in BOTH_RIGHT and SPLIT cases, though not explicitly defined for BOTH_LEFT. Inferred that BOTH_LEFT may involve swapping G cards within the left half.
- **state-prediction-q08-h20**: Indicates that for K1 (G) in SPLIT, the right G card is moved to the end, suggesting that in BOTH_LEFT, the two G cards may be swapped within the left half.

## Execution Checklist
1. **Locate G cards**: Check positions of G cards in the current queue.
   - Current queue: G90 (pos 1), B66 (pos 2), G94 (pos 3), R16 (pos 4), B78 (pos 5), R9 (pos 6).
   - G cards are at positions 1 and 3 (BOTH_LEFT case).

2. **Apply K1 rule for BOTH_LEFT**:
   - Swap the two G cards within the left half (positions 1–3) if they are in different positions.
   - New positions: G94 (pos 1), B66 (pos 2), G90 (pos 3).

3. **Generate new queue state**:
   - Resulting queue: G94, B66, G90, R16, B78, R9.

## Cautions
- Assumes consistent rule application for key-case pairs (K1 and BOTH_LEFT).
- If the environment feedback contradicts expected outcomes, adjust the rule application.
- Ensure the same key and case use the same rearrangement rule across all instances.