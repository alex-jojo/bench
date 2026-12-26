# Predict K3 Green BOTH_LEFT Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) when both green cards are in positions 1–3 (BOTH_LEFT configuration).

## Possible Strategies
Apply the K3-specific rearrangement rule for the BOTH_LEFT branch, which involves moving green cards to positions 3 and 4 while shifting other cards accordingly.

## Retrieved Lessons
- **state-prediction-q09-h04**: Demonstrates that for K3 (Green) in BOTH_LEFT, green cards are moved to positions 3 and 4.
- **state-prediction-q09-h16**: Mentions that for K3 BOTH_LEFT, green cards are moved to positions 3 and 4 after position swaps.
- **k3-green-split-rearrangement**: Provides a pattern for green card movement in different branch types, though not directly applicable to BOTH_LEFT.

## Execution Checklist
1. Confirm both green cards are in positions 1–3 (BOTH_LEFT case)
2. Apply the K3-BOTH_LEFT rearrangement rule:
   - Move the first green card (position 1) to position 3
   - Move the second green card (position 2) to position 4
   - Shift cards from original positions 3 and 4 to positions 1 and 2 respectively
3. Verify the new queue state matches the expected transformation:
   - Original: [G25, G11, R75, B98, B85, R38]
   - Expected: [R75, B98, G25, G11, B85, R38]

## Cautions
- The retrieved skills focus primarily on SPLIT configurations for K3, so this rule is inferred from indirect evidence.
- Ensure no other card positions are altered beyond the specified green card movements.
- If the actual rule differs from the inferred pattern, the prediction will be incorrect.

Current observations and environment feedback always override this skill.