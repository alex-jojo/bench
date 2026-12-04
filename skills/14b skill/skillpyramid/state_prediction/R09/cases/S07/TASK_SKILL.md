# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration changes after a button press based on inspection pair relationships (direct/indirect/disconnected)

## Possible Strategies
1. Analyze current track connectivity for the inspection pair (BE)
2. Classify relationship as direct, indirect, or disconnected
3. Apply toggle rule: add track if disconnected/indirect, remove if direct
4. Preserve all other tracks unchanged

## Retrieved Lessons
- **button-press-track-toggle-based-on-relationship**: Confirmed that buttons toggle tracks between their assigned pairs based on pre-press connectivity status. K3 (BE) adds BE if absent and removes it if present.
- **state-prediction-r09-h10**: Validated that K3 toggles BE track when relationship is direct (removes BE) or indirect/disconnected (adds BE). Ambiguous cases involve non-assigned tracks but core rule holds for direct relationships.

## Execution Checklist
1. Check if BE track exists in current tracks (AC, AD, AE, BD, CE, DE) → Not present
2. Determine connectivity between B and E:
   - Direct: No BE track
   - Indirect: B-D-E path exists (BD + DE)
3. Apply toggle rule for indirect connection: Add BE track
4. Maintain all other tracks (AC, AD, AE, BD, CE, DE)

## Cautions
- Same button may have different effects in different initial states (e.g., K2 sometimes adds non-CD tracks)
- Requires accurate pre-press connectivity analysis (B-E indirect via BD-DE)
- Unresolved cases exist where non-inspection-pair tracks are modified (e.g., K1 adding DE instead of toggling AB)

Current observations and environment feedback always override this skill.