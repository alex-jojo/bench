# Track Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1, considering the pre-press relationship between stations A and B.

## Possible Strategies
1. Analyze current track connectivity for AB pair
2. Classify pre-press relationship as direct/indirect/disconnected
3. Apply rule-based edit from inspection pair and relationship
4. Generate updated track list

## Retrieved Lessons
- From **state-prediction-r11-h15**: When K1 is pressed and AB is indirect (connected via other stations), the edit is to add BE.
- From **state-prediction-r11-h07**: K1 operations depend on pre-press relationship - direct removes AB, disconnected removes AC, indirect adds BE.
- From **state-prediction-r11-h10**: K1 toggles AB track based on direct/indirect/disconnected status.

## Execution Checklist
1. **Check connectivity between A and B**:
   - Direct: Track AB exists
   - Indirect: A and B connected via other stations (e.g., A-C-B)
   - Disconnected: No path between A and B

2. **Classify relationship**:
   - Current tracks: AC, AD, BC, BD, CD, CE, DE
   - A connected to C/D; B connected to C/D → Path A-C-B or A-D-B exists → **Indirect**

3. **Apply rule for K1 with indirect AB**:
   - Based on **state-prediction-r11-h15** and **state-prediction-r11-h07**, this triggers **add BE**

4. **Update track list**:
   - Add BE to existing tracks: AC, AD, BC, BD, CD, CE, DE, **BE**

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Rule application depends on consistent button-relationship mapping
- Conflicting rules exist for K1 (add BE vs. toggle AB) - prioritize indirect→add BE based on most consistent evidence

Current observations and environment feedback always override this skill.