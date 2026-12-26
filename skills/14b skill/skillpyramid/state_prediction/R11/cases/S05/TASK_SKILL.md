# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Track Map Prediction with Button Press Effects

## Possible Strategies
1. Identify the inspection pair for the button (K3 → BE)
2. Determine the pre-press relationship between the pair (direct/indirect/disconnected)
3. Apply the button's edit rule for that relationship
4. Update the track map with the edit

## Retrieved Lessons
- **state-prediction-r11-h19**: K3 (BE) removes CE when BE is disconnected (no direct or indirect path). If BE is indirectly connected (via C), remove a track connected to E (e.g., CE).
- **state-prediction-r11-h05**: K3 toggles tracks connected to E when BE is disconnected (e.g., removes CE or adds AE).
- **state-prediction-r11-h15**: K3 removes a track connected to E (e.g., CE) when BE is indirectly connected (via C).

## Execution Checklist
1. **Identify Inspection Pair**: K3 → BE
2. **Check Pre-Press Relationship**:
   - Direct: BE exists? ❌ (Current tracks: AB, AC, AD, AE, BC, CE, DE)
   - Indirect: Path exists? ✅ (B-C-E)
   - Disconnected: ❌
3. **Apply Edit Rule for K3 (Indirect BE)**:
   - Remove a track connected to E (e.g., CE)
4. **Update Track Map**:
   - Before: [AB, AC, AD, AE, BC, CE, DE]
   - After: [AB, AC, AD, AE, BC, DE]

## Cautions
- Rules are based on observed patterns but may not be universally consistent.
- Track selection for removal (e.g., CE over other E-connected tracks) may depend on unstated criteria.
- Always verify the pre-press relationship using the current track map before applying rules.

Current observations and environment feedback always override this skill.