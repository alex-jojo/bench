# Key-Driven Color-Position Rearrangement 

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with color B and positional case BOTH_LEFT.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Confirm they are in positions 1–3 (BOTH_LEFT case).
3. Apply the rule that pressing K2 moves both B cards to the right half (positions 4–6).
4. Generate the predicted queue state after the rearrangement.

## Retrieved Lessons
- **key-driven-color-position-rearrangement**: Color-based rearrangement logic (B cards move to right on BOTH_LEFT).
- **state-prediction-q09-h09**: Key press effects (BOTH_LEFT → right half).
- **state-prediction-q09-h07**: Position case handling (BOTH_LEFT → right half).

## Execution Checklist
- **Identify B cards**: Current queue has B91 (pos 2) and B4 (pos 3).
- **Verify case**: Both B cards are in positions 1–3 (BOTH_LEFT).
- **Apply rule**: Move B cards to right half (positions 4–6).
- **Generate new queue**: 
  - Left half (positions 1–3): G12, R10, R21.
  - Right half (positions 4–6): B91, B4, G36.

## Cautions
- Same key/case combinations use consistent rearrangement rules.
- Queue remains unchanged on press but costs action.
- Observed exceptions (e.g., partial movement) may require further validation.
- Final queue must match the predicted state after applying the rule.

Current observations and environment feedback always override this skill.