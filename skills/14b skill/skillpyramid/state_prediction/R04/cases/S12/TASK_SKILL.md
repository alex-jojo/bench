# Track Modification Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track configuration after pressing K2 (CD inspection pair) based on the pre-press relationship between C and D.

## Possible Strategies
1. **Classify the pre-press relationship** between C and D:
   - Direct: CD track exists
   - Indirect: C and D are connected via other stations but no direct CD track
   - Disconnected: No path between C and D

2. **Apply K2-specific rules** based on the relationship:
   - Direct: Remove CD track (per state-prediction-r04-h16)
   - Indirect: Remove BD track (per state-prediction-r04-h12/h13)
   - Disconnected: Add CD track (per state-prediction-r04-h12/h19)

3. **Compute the new track state** by applying the edit to the current tracks.

## Retrieved Lessons
- From **state-prediction-r04-h12**: K2 removes BD when CD is indirectly connected, adds CD when disconnected.
- From **state-prediction-r04-h16**: K2 removes CD when directly connected.
- From **state-prediction-r04-h19**: K2 removes AB when CD is directly connected (conflicting with h16, but h16 has stronger direct evidence).

## Execution Checklist
1. **Analyze current tracks** for CD relationship:
   - Current tracks include CD → relationship is **direct**

2. **Identify K2 edit rule** for direct relationship:
   - Remove CD track (per state-prediction-r04-h16, supported by step 6 evidence)

3. **Apply the edit**:
   - Remove CD from the current tracks: AB, AC, AD, BD, BE, CE, DE

## Cautions
- Conflicting rules exist for K2 direct (some suggest removing CD, others AB). Prioritize rules with direct evidence (state-prediction-r04-h16).
- Assumes consistent rule application for K2+direct relationship.
- No rule table provided, so relies on trajectory-based pattern matching.

Current observations and environment feedback always override this skill.