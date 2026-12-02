# Queue State Prediction for K3 (Green) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the card queue state after pressing K3 (which inspects color G) when both G cards are in positions 1–3 (BOTH_LEFT case).

## Possible Strategies
1. Identify the two G cards in the current queue (G35 and G19).
2. Confirm they are in positions 2 and 3 (BOTH_LEFT).
3. Apply the K3-specific rule for BOTH_LEFT: Move the leftmost G to front and the rightmost G to end.
4. Update the queue with these transformations.

## Retrieved Lessons
- **color-based-card-rearrangement**: Same key and position case always apply the same deterministic rule.
- **state-prediction-q01-h13**: K3 with BOTH_LEFT moves leftmost G to front and rightmost G to end.
- **state-prediction-q01-h06**: Position case validation for color G.

## Execution Checklist
1. Validate current queue: [B41, G35, G19, R42, R52, B50].
2. Locate G cards: Positions 2 (G35) and 3 (G19) → BOTH_LEFT confirmed.
3. Apply K3-BOTH_LEFT rule:
   - Move G35 (position 2) to front (position 1).
   - Move G19 (position 3) to end (position 6).
4. Update queue: [G35, B41, R42, R52, B50, G19].

## Cautions
- Assumes K3-BOTH_LEFT rule from H13 applies universally (only one observed instance).
- Does not account for potential hidden state variables or unobserved configurations.
- Requires accurate position case classification (BOTH_LEFT) to avoid incorrect rule application.

Current observations and environment feedback always override this skill.