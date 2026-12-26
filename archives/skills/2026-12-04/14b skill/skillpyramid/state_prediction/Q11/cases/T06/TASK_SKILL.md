# Queue-Rearrangement K1 Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (which inspects color R) when the two R cards are in SPLIT positions (one in positions 1–3, one in positions 4–6).

## Possible Strategies
Apply the K1-specific rule for the SPLIT case: when R cards are split, pressing K1 swaps the leftmost R card with the card in position 3. This rule is derived from observed patterns in state-prediction-q11-h12, where pressing K1 on split R cards resulted in the left R card moving to position 3.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Confirms that key-specific rules exist for each color distribution case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q11-h12**: Observes that pressing K1 on split R cards swaps the left R card with position 3 (e.g., R at position 2 moved to 3).
- **state-prediction-q11-h10**: Notes that K1's effects on split R cards are inconsistent in some trajectories but provides context for rule validation.

## Execution Checklist
1. **Identify R card positions**: In the current queue `[R36, G96, B30, G46, B70, R42]`, R cards are at positions 1 and 6 (SPLIT configuration).
2. **Apply K1-specific rule for SPLIT**: Swap the left R card (position 1) with position 3.
3. **Predict new queue**: After swapping positions 1 and 3, the queue becomes `[B30, G96, R36, G46, B70, R42]`.

## Cautions
- This rule is based on limited observations (e.g., h12) and may not apply universally if untested variations exist.
- Avoid assuming effects for untested cases (e.g., K1 on BOTH_LEFT or BOTH_RIGHT for R).
- If the observed behavior deviates from the rule, re-evaluate using additional trajectory data.

Current observations and environment feedback always override this skill.