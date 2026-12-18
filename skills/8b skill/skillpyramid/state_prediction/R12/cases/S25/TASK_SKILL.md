# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button, focusing on the inspection pair's relationship and track modification rules.

## Possible Strategies
1. Identify the inspection pair from the button (e.g., K3 → BE).
2. Determine the pre-press relationship by checking track existence and connectivity.
3. Apply the button's toggle rule based on the pre-press relationship.
4. Predict the post-press track configuration by adding/removing the target track.

## Retrieved Lessons
- **K3 (BE) Toggle Rule**: Pressing K3 toggles the BE track. If BE is absent (disconnected), it is added; if present, it is removed (state-prediction-r12-h12).
- **Relationship Classification**: Pre-press relationship is "disconnected" if no direct/indirect route exists (state-prediction-r12-h02).
- **Consistent Button Behavior**: The same button and relationship always select the same edit (state-prediction-r12-h09).

## Execution Checklist
- **Pre-Press Check**: Verify current tracks are empty (initial observation confirms this).
- **Relationship Classification**: Since no tracks exist, BE is "disconnected".
- **Apply Toggle Rule**: Pressing K3 adds BE (as it is absent).
- **Post-Press State**: Track BE is present, making the relationship "direct".

## Cautions
- Assumes the button toggles the inspection pair track (BE) directly. Other rules (e.g., adding BD) are not applicable here.
- No indirect paths exist in the initial state, so "disconnected" is the correct pre-press classification.

Current observations and environment feedback always override this skill.