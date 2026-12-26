# Track Modification Predictor for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) by evaluating the pre-press relationship and applying rule-based modification.

## Possible Strategies
1. Determine the pre-press relationship of BE pair (direct/indirect/disconnected)
2. Apply K3 modification rules based on the relationship state
3. Maintain all tracks unchanged except the modified one

## Retrieved Lessons
- From state-prediction-r09-h10: When BE is direct, K3 removes a track connected to B or E (e.g., BC in H10-step6)
- From state-prediction-r09-h14: When BE is direct, K3 removes a track connected to B or E (e.g., BC in H14-step7)
- From button-action-based-on-inspection-pair-relationship: Direct relationships trigger removal of connected tracks

## Execution Checklist
1. Confirm BE pair relationship:
   - Current tracks include BE → relationship is "direct"
2. Apply K3 rule for direct BE relationship:
   - Remove one track connected to B (AB, BC, BD, BE) or E (AE, BE, CE, DE)
   - Based on historical patterns, BC is a likely target for removal
3. Maintain all other tracks unchanged

## Cautions
- The exact track to remove when multiple options exist is not strictly defined
- Historical examples show BC removal, but other connected tracks could be targets
- Always verify against the current track configuration and environment feedback

Current observations and environment feedback always override this skill.