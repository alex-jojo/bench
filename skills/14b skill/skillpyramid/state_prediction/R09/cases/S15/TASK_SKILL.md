# Track Modification Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3, considering the pre-press relationship state of its inspection pair BE.

## Possible Strategies
1. Determine the pre-press relationship between B and E (direct/indirect/disconnected)
2. Apply the rule: If BE is direct, remove a track connected to B or E (specifically BC based on observed patterns)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r09-h10: When BE was direct, pressing K3 removed BC (a track connected to B)
- From state-prediction-r09-h14: When BE was direct, pressing K3 removed BC (consistent with above)
- From state-prediction-r09-h05: K3 removes tracks connected to B when BE is direct

## Execution Checklist
1. Confirm current tracks: AB, AD, AE, BC, BD, BE, CD
2. Check BE relationship: Direct (BE track exists)
3. Apply rule: Remove BC (track connected to B)
4. Resulting tracks: AB, AD, AE, BD, BE, CD

## Cautions
- The rule to remove BC when BE is direct is based on specific trajectory examples and may not generalize perfectly
- If BC is not present in the track set, the agent should identify another track connected to B or E for removal
- Always verify the pre-press relationship classification before applying the rule

Current observations and environment feedback always override this skill.