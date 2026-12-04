# Queue Rearrangement Prediction for K2 (G) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (which inspects color G) when the G cards are in a SPLIT configuration (one in positions 1-3, one in positions 4-6).

## Possible Strategies
1. Identify the two G cards in the current queue (G49 at position 2 and G97 at position 5).
2. Confirm the SPLIT configuration (one G in left half, one in right half).
3. Apply the observed rule for K2/SPLIT: Swap the two B cards in the queue (B48 at position 1 and B58 at position 3).
4. Predict the resulting queue state based on this rule.

## Retrieved Lessons
- **color-configuration-based-queue-rearrangement-framework**: Confirms that key actions depend on color card configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q12-h16**: Provides evidence that pressing K2 with G cards in SPLIT configuration swaps the two B cards in the queue (e.g., positions 3 and 6 in that instance).

## Execution Checklist
1. **Identify G cards**: Confirm positions of both G cards (G49 at position 2, G97 at position 5).
2. **Verify SPLIT case**: One G in positions 1-3 (position 2), one G in positions 4-6 (position 5).
3. **Apply K2/SPLIT rule**: Swap the two B cards (B48 at position 1 and B58 at position 3).
4. **Predict new queue**: Resulting queue becomes [B58, G49, B48, R10, G97, R30].

## Cautions
- The rule for K2/SPLIT (swapping B cards) is inferred from limited evidence (state-prediction-q12-h16) and may not generalize to all cases.
- If the B cards are not in positions 1-3 (e.g., if one is in positions 4-6), the rule may need adjustment.
- Always prioritize explicit observations over assumptions when multiple rules could apply.

Current observations and environment feedback always override this skill.