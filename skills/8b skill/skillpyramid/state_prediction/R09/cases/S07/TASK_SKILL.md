# Track Map Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by analyzing the pre-press relationship between stations B and E and applying the button's edit rule.

## Possible Strategies
1. Identify the inspection pair (BE) and determine its pre-press relationship (direct, indirect, disconnected).
2. Apply the rule for K3 based on the pre-press relationship.
3. Predict the resulting track map after the edit.

## Retrieved Lessons
- **K3 (BE) Rule**: Pressing K3 toggles the BE track. If absent (disconnected or indirect), it is added (direct); if present, it is removed (disconnected).
- **Relationship Classification**: 
  - **Direct**: Track exists between B and E.
  - **Indirect**: Connected via other stations (e.g., B-D-E).
  - **Disconnected**: No route exists.

## Execution Checklist
1. **Pre-Press Relationship Check**: 
   - Current tracks: AC, AD, AE, BD, CE, DE.
   - BE track is absent.
   - B is connected to D (BD), D is connected to E (DE) → indirect path exists.
   - **Classification**: Indirect (connected via D).
2. **Apply K3 Rule**: 
   - Since BE is absent and the relationship is indirect, pressing K3 adds the BE track.
3. **Post-Press Track Map**: 
   - Original tracks remain: AC, AD, AE, BD, CE, DE.
   - Added track: BE.
   - **Resulting Tracks**: AC, AD, AE, BD, CE, DE, BE.

## Cautions
- Assumes consistent button behavior as per the rule table.
- Dependent on accurate initial track state; verify observations before applying edits.
- The rule may vary in edge cases (e.g., indirect path disruption), but the primary effect is toggling the BE track.

Current observations and environment feedback always override this skill.