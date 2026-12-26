# Color-Queue Prediction for K3 (Split G Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color G) when the two G cards are in a SPLIT configuration (one in positions 1–3, one in positions 4–6).

## Possible Strategies
1. Identify the positions of the two G cards in the current queue.
2. Confirm the SPLIT configuration (one G in left half, one in right half).
3. Apply the K3/SPLIT rearrangement rule from observed patterns in `state-prediction-q01-h17` and `state-prediction-q01-h06`.
4. Compute the resulting queue state based on the rule.

## Retrieved Lessons
- From `state-prediction-q01-h17`: When G cards are SPLIT, pressing K3 swaps the G cards and moves the left G to position 4, the right G to position 5.
- From `state-prediction-q01-h06`: When G cards are SPLIT, pressing K3 swaps the G cards and moves them to the right half (positions 4–6).

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue.
   - Current queue: `[R3, B10, G18, R17, G56, B46]`
   - G cards: G18 (position 3), G56 (position 5) → SPLIT configuration confirmed.

2. **Apply K3/SPLIT rule**:
   - Based on `state-prediction-q01-h17`, move G18 (left G) to position 4 and G56 (right G) to position 5.
   - The cards displaced by this move (R17 at position 4 and B46 at position 6) are shifted left to fill gaps.

3. **Compute new queue**:
   - G18 moves to position 4.
   - G56 moves to position 5.
   - R17 (originally at position 4) moves to position 3.
   - B46 (originally at position 6) moves to position 6 (unchanged).

4. **Final queue**:
   - `[R3, B10, R17, G18, G56, B46]`

## Cautions
- The exact K3/SPLIT rule is inferred from limited observations and may not be universally applicable.
- If the rule differs from observed patterns (e.g., G cards are moved to positions 4 and 6 instead of 4 and 5), this prediction will be incorrect.
- Always verify with environment feedback if possible.

Current observations and environment feedback always override this skill.