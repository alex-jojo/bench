# Color-Branch Rearrangement Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue Rearrangement Prediction for Instance Q02 when pressing K1 with color B in BOTH_RIGHT case.

## Possible Strategies
1. Identify the target color (B) cards in the queue.
2. Determine their position case (BOTH_RIGHT).
3. Apply the K1-BOTH_RIGHT rule: 
   - Move the first B (position 4) to position 3.
   - Move the second B (position 5) to position 4.
   - Move the last card (position 6) to position 5.
   - Move the original position 3 card to position 6.

## Retrieved Lessons
- From state-prediction-q02-h06: Observed that pressing K1 with both B cards in the right half (positions 4-6) results in swapping positions 3 and 4, moving the last card (position 6) to position 5, and the original position 3 card to position 6.
- From state-prediction-q02-h07: Confirmed that K1-BOTH_RIGHT behavior involves moving B cards leftward and shifting the last card into position 5.

## Execution Checklist
1. **Identify B Cards**: Locate the two blue cards in the queue.
2. **Validate Position Case**: Confirm both B cards are in positions 4-6.
3. **Apply Rearrangement**:
   - Move B card from position 4 to position 3.
   - Move B card from position 5 to position 4.
   - Move card from position 6 to position 5.
   - Move card from original position 3 to position 6.

## Cautions
- This rule is derived from observed behavior in state-prediction-q02-h06 and may not generalize to all instances.
- Ensure the position case is correctly identified before applying the rule.
- Unobserved cases (e.g., K1-BOTH_LEFT) should be treated as unknown.

Current observations and environment feedback always override this skill.