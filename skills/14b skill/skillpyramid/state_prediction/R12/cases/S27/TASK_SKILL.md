# Predict Track Edit for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 button, based on the pre-press relationship classification of AB pair (direct/indirect/disconnected).

## Possible Strategies
1. Classify AB relationship before K1 press:
   - Direct: AB track exists
   - Indirect: No direct AB track but connected via other stations
   - Disconnected: No route between A and B

2. Apply K1's rule for the identified relationship:
   - Direct: Remove BE track (per state-prediction-r12-h02)
   - Indirect: Add AB track (per state-prediction-r12-h12)
   - Disconnected: Add AE track (per state-prediction-r12-h12)

## Retrieved Lessons
- From state-prediction-r12-h02: When AB is direct, K1 removes BE track (evidenced in trajectory H02 step 3).
- From state-prediction-r12-h12: When AB is disconnected, K1 adds AE track (trajectory H12 step 2); when indirect, adds AB track (trajectory H12 step 6).

## Execution Checklist
1. Confirm current track state: [AB, AC, AD, AE, BC, BD, BE, CD]
2. Classify AB relationship:
   - Direct (AB track exists)
3. Apply K1 rule for direct relationship:
   - Remove BE track from current map
4. Final track map: [AB, AC, AD, AE, BC, BD, CD]

## Cautions
- Relationship classification depends on current track state; same action may have different effects in different states.
- Rule for K1 when AB is direct (remove BE) was observed once in trajectory H02. Additional validation needed for edge cases.
- If BE track is not present, this rule may not apply. Always verify BE's presence in the current state before applying this edit.

Current observations and environment feedback always override this skill.