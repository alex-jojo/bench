# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: Confirm the station pair (AB, CD, or BE) associated with the button (K1: AB, K2: CD, K3: BE).
2. **Check Track Presence**: 
   - If the inspection pair's track exists → **Direct** relationship
   - If the inspection pair's track does not exist:
     - If alternative routes exist → **Indirect** relationship
     - If no routes exist → **Disconnected** relationship
3. **Apply Toggle Rule**:
   - If track exists → remove it (transition to indirect/disconnected)
   - If track does not exist → add it (transition to direct)
4. **Update Map State**: Modify the track's presence and reclassify relationships for affected pairs.

## Retrieved Lessons
- **button-track-toggle-classification**: Toggles tracks and assesses connectivity based on inspection pairs. Only the inspection pair's track is modified. Relationships are classified based on the inspection pair's track state, not other tracks.

## Execution Checklist
- **Verify Inspection Pair**: Confirm K1 is assigned to AB.
- **Check Track Existence**: AB exists in the current tracks (`before` contains AB).
- **Classify Pre-Press Relationship**: AB has a direct connection (track exists).
- **Apply Toggle**: Remove AB from the track map.
- **Post-Press Tracks**: Remaining tracks are AC, AD, AE, BC, BD, BE, CE.
- **Post-Press Relationship**: AB becomes indirect (connected via C/D/E).

## Cautions
- Assumes consistent button behavior across states.
- Requires accurate initial observation (e.g., AB must be explicitly listed in `before`).
- No unintended edits to non-inspection-pair tracks (e.g., CD or BE are unaffected).

Current observations and environment feedback always override this skill.