# Track Map Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 once, based on the pre-press relationship between A and B.

## Possible Strategies
1. Classify the relationship between A and B as direct/indirect/disconnected
2. Apply the rule-based edit for K1 based on the relationship classification
3. Preserve all tracks not involved in the edit

## Retrieved Lessons
- From **state-prediction-r10-h13**: When K1 is pressed and AB is indirect, BD is added. When AB is direct, the edit is not explicitly defined but inferred from other rules.
- From **state-prediction-r10-h17**: When AB is directly connected (direct relationship), pressing K1 removes the AB track. This aligns with observed steps where direct AB connections were removed upon K1 press.
- From **state-prediction-r10-h08**: When AB is directly connected, K1 may remove a track incident to A (e.g., AE), but this appears to be a less consistent pattern compared to the direct removal of AB.

## Execution Checklist
1. **Classify AB relationship**:
   - Direct: AB track exists (confirmed in current tracks)
   - Indirect: No direct AB track but connected via other stations
   - Disconnected: No route between A and B

2. **Determine K1 edit operation**:
   - If **direct**: Remove AB track (based on h17 and h13 patterns)
   - If **indirect**: Add a track connected to B (e.g., BD, as seen in h13 and h06)
   - If **disconnected**: Add AB track (as seen in h01 and h12)

3. **Apply the edit**:
   - Remove AB from the current tracks (since AB is directly connected)

4. **Output resulting tracks**:
   - All original tracks except AB

## Cautions
- Relationship classification depends on both direct tracks and connectivity paths. Ensure accurate classification before applying rules.
- Same action may have different effects in different states, but the same button and relationship always select the same edit within the instance.
- Conflicting rules exist in retrieved skills (e.g., h08 suggests removing AE instead of AB for direct AB). Prioritize rules with stronger evidence (e.g., h17's direct removal of AB).

Current observations and environment feedback always override this skill.