# Predict Track Edit for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map modifications after pressing K3 (BE inspection pair) based on the pre-press relationship classification (direct/indirect/disconnected).

## Possible Strategies
1. Classify BE relationship in the initial state using connectivity analysis
2. Apply rule-based edit for K3+relationship using observed patterns
3. Output the final track configuration after the single edit

## Retrieved Lessons
- **state-prediction-r12-h12**: K3 (BE) edit rules: 
  - Direct: Add AB (if missing)
  - Indirect: Remove BD (from indirect path B-D-E)
  - Disconnected: Add BD (to create indirect path)
- **state-prediction-r12-h02**: K3 (BE) edit rules:
  - Direct: Add AD
  - Indirect: Remove BD
  - Disconnected: Add BD
- **state-prediction-r12-h06**: K3 (BE) edit rules:
  - Direct: Add AD
  - Indirect: Remove CE
  - Disconnected: Add BD

## Execution Checklist
1. **Classify BE relationship**:
   - Current tracks: AB, AD, BC, BD, CE, DE
   - B connected to D and C; E connected to D and C
   - B-E connected via B-D-E and B-C-E paths
   - No direct BE track → **indirect** relationship

2. **Apply K3 edit for indirect BE**:
   - From **state-prediction-r12-h12**: Remove BD (part of B-D-E path)
   - From **state-prediction-r12-h06**: Remove CE (part of B-C-E path)
   - Conflict resolution: Prioritize **state-prediction-r12-h12** as it explicitly addresses indirect BE removal of BD in similar contexts

3. **Modify track map**:
   - Remove BD from current tracks
   - Final tracks: AB, AD, BC, CE, DE

## Cautions
- Conflicting rules exist between retrieved skills (remove BD vs. remove CE for indirect BE)
- Always verify with environment feedback if multiple rule interpretations exist
- Rule consistency depends on the specific instance's relationship classification

Current observations and environment feedback always override this skill.