# Track Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press of K3, considering the pre-press relationship between stations B and E.

## Possible Strategies
1. Analyze the current track configuration to determine the relationship between B and E (direct/indirect/disconnected).
2. Apply the rule-defined edit for K3 based on this relationship.
3. Compute the resulting track set after applying the edit.

## Retrieved Lessons
- From **state-prediction-r10-h13**: When K3 is pressed and B-E are directly connected, the action is to add a track not directly related to BE (e.g., AC in Step 6 of H13).
- From **state-prediction-r10-h11**: Confirms that when BE is directly connected, K3 adds AC (Step 6 of H11).
- From **state-prediction-r10-h08**: While this skill focuses on disconnected/indirect relationships, it supports the pattern that K3's action depends on the pre-press relationship.

## Execution Checklist
1. **Current Tracks**: AB, AE, BC, BD, BE, CD, CE, DE.
2. **BE Relationship**: Direct (BE track is present).
3. **K3 Action**: Add AC (based on retrieved skills for direct BE relationship).
4. **Modified Tracks**: All original tracks plus AC.

## Cautions
- The rule for K3 when BE is direct (add AC) is derived from specific trajectory examples and may not generalize without further testing.
- If the relationship classification differs (e.g., indirect), the action would change (e.g., adding BE).
- Always verify the pre-press relationship using the current track configuration.

Current observations and environment feedback always override this skill.