# Predict Track State After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 (BE) and classify the connectivity of stations B and E before the press.

## Possible Strategies
1. **Identify K3's Effect**: Determine whether pressing K3 adds or removes the track between B and E based on the current state.
2. **Modify Tracks**: Apply the button's effect to the BE pair.
3. **Classify Connectivity**: Check if B and E are directly connected, indirectly connected, or disconnected.

## Retrieved Lessons
- **Toggle Rule**: Pressing K3 toggles the presence of the track between B and E. If the track is absent, it is added; if present, it is removed (state-prediction-r08-h07).
- **State Dependency**: The classification of BE's connectivity depends on the track map before the press (state-prediction-r08-h02).
- **Consistency Check**: K3's effect is consistent with toggling the BE track, though some steps may show inconsistencies (state-prediction-r08-h19).

## Execution Checklist
1. **Current Track State**: Check if BE is present in the initial tracks.
   - Initial tracks: AC, AD, AE, BD, CE, DE → BE is **not present**.
2. **Apply K3 Press**:
   - Since BE is not present, pressing K3 **adds** the track BE.
3. **Update Track Map**:
   - Final tracks: AC, AD, AE, BD, CE, DE, **BE**.
4. **Classify Connectivity**:
   - Before pressing K3, B and E are **disconnected** (no direct or indirect track).
   - After adding BE, B and E are **directly connected**.

## Cautions
- **Button Effect Consistency**: Ensure the button press strictly toggles the BE track. If inconsistencies arise (e.g., unintended track removals), verify the current state before pressing.
- **State-Dependent Classification**: The classification of BE's connectivity depends on the track map before the press. Recheck the state if the button press affects other tracks indirectly.
- **Environmental Feedback**: Current observations and environment feedback always override this skill. Adjust predictions if the actual outcome differs from the expected toggle rule.