# Color-Based Queue Prediction for K2 (R) with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color R) with case BOTH_LEFT, ensuring the two R cards are in positions 1–3.

## Possible Strategies
1. **Identify R cards**: Locate both R cards in the current queue.
2. **Check positions**: Verify if both R cards are in the left half (positions 1–3).
3. **Apply BOTH_LEFT rule**: Swap R cards to maintain their positions in the left half if they are already there.
4. **Generate prediction**: Output the queue after applying the rule.

## Retrieved Lessons
- **color-based-card-rearrangement**: Rearrange cards based on key color and positional rules.
- **state-prediction-q03-h12**: Use position-based rules (BOTH_LEFT, BOTH_RIGHT, SPLIT) to determine rearrangement.

## Execution Checklist
- **Locate R cards**: Check positions 1–3 for both R cards.
- **Verify case**: Confirm both R cards are in the left half (positions 1–3).
- **Apply rule**: If both R cards are in the left half, swap them to maintain their positions (no change if already in correct positions).
- **Output queue**: Return the queue after applying the rule.

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- May fail if initial queue violates positional constraints.
- If the queue remains unchanged, the action still costs one budget.

Current observations and environment feedback always override this skill.