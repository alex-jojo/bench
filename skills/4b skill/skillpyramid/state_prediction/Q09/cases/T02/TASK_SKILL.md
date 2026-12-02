# Key-Driven Color-Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with positional case BOTH_RIGHT.

## Possible Strategies
1. Identify the color associated with K2 (B).
2. Locate both B cards in the current queue (positions 5 and 6).
3. Apply the BOTH_RIGHT rule: move both B cards to the left half (positions 1–3).
4. Predict the resulting queue state after rearrangement.

## Retrieved Lessons
- **BOTH_RIGHT → LEFT**: When both cards are in the right half, pressing K2 moves them to the left (e.g., state-prediction-q09-h09, state-prediction-q09-h13).
- **Queue Consistency**: The six card IDs remain unchanged; only their positions shift (e.g., state-prediction-q09-h07, state-prediction-q09-h13).

## Execution Checklist
- **Identify Key Color**: K2 → B.
- **Locate Cards**: B26 (position 5), B74 (position 6).
- **Apply Rule**: Move both B cards to the left half.
- **Predict Result**: B26 and B74 occupy positions 1–3, pushing existing left cards (R62, G76, R55) to the right.

## Cautions
- Position case rules apply only to the inspected color.
- Queue identity remains unchanged; only card positions shift.
- Ambiguity in split cases may require additional checks (e.g., state-prediction-q09-h09).

Current observations and environment feedback always override this skill.