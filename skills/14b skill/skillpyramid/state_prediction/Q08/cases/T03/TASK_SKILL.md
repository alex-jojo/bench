# Queue Transformation Prediction for K3 (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the target color (B) cards are in the BOTH_RIGHT position case (positions 4-6).

## Possible Strategies
1. Identify the B cards in the current queue (positions 5 and 6: B13, B50)
2. Apply the K3-BOTH_RIGHT rearrangement rule from instance-specific observations
3. Compute the transformed queue state based on the rule

## Retrieved Lessons
- From *state-prediction-q08-h03*: K3-BOTH_RIGHT cases involve indirect swaps of non-B cards (e.g., G cards in positions 2 and 6)
- From *state-prediction-q08-h05*: K3-BOTH_RIGHT rules are inconsistent across instances but often involve position swaps
- From *key-branch-rearrangement-framework*: The same key-branch combination always applies the same deterministic rule

## Execution Checklist
1. **Validate Position Case**: Confirm both B cards are in positions 4-6 (current queue: positions 5 and 6)
2. **Apply Rule**: Based on observed patterns, swap positions 3 and 5 (as seen in K2-BOTH_RIGHT rules)
   - Position 3 (G99) ↔ Position 5 (B13)
3. **Compute New State**:
   - Original: [R74, G22, G99, R55, B13, B50]
   - After swap: [R74, G22, B13, R55, G99, B50]

## Cautions
- No explicit rule table provided for this instance
- K3-BOTH_RIGHT behavior may vary across instances
- Always verify the rule against the most recent observation data

Current observations and environment feedback always override this skill.