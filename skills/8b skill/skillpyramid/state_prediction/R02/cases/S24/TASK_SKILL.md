# Predict Track State After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and classify the pre-press relationship for the inspection pair after pressing a button.

## Possible Strategies
1. **Identify Inspection Pair**: Determine the stations associated with the button (K3 → BE).
2. **Check Pre-Press Track Presence**: Confirm if the BE track exists in the current state.
3. **Apply Toggle Logic**: Remove BE if present (as K3 toggles it).
4. **Classify Post-Press Connectivity**: Determine if BE is disconnected or indirect after removal.

## Retrieved Lessons
- **K3 (BE)** toggles the BE track (from `button-toggle-inspection-track`).
- Pre-press relationship for BE is **direct** if BE exists (from `state-prediction-r02-h06`).
- After removal, check alternate routes (e.g., B → C → E) to classify as indirect (from `state-prediction-r02-h07`).

## Execution Checklist
- **Current Tracks**: AB, AC, AE, BC, BD, BE, CD, CE, DE.
- **Button Action**: K3 (BE toggle).
- **Pre-Press Check**: BE exists → **Direct** relationship.
- **Edit**: Remove BE.
- **Post-Press Tracks**: AB, AC, AE, BC, BD, CD, CE, DE.
- **Post-Press Classification**: B and E are connected via C → **Indirect**.

## Cautions
- Assumes K3 strictly toggles BE; no indirect effects on other tracks.
- Valid only if BE is the only track between B and E. If alternate routes exist, post-press classification may vary.
Current observations and environment feedback always override this skill.