# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing pre-press connectivity and applying inspection pair toggle rules.

## Possible Strategies
1. Identify K1's target track (AB) from inspection_pairs
2. Check pre-press relationship using track-presence-connectivity-check
3. Apply toggle operation to AB track
4. Predict new track configuration and connectivity

## Retrieved Lessons
- K1 toggles AB track (state-prediction-r06-h20)
- Pre-press relationship classification uses track presence and connectivity (button-press-relationship-check)
- Track toggles maintain other tracks unchanged (state-prediction-r06-h07)

## Execution Checklist
1. **Verify Current Tracks**: AB, AC, AD, AE, BD are present
2. **Determine Pre-Press Relationship**:
   - AB track is present → direct connection
3. **Apply K1 Edit**:
   - Remove AB track (toggling present→absent)
4. **Predict Post-Press Tracks**:
   - Remaining tracks: AC, AD, AE, BD
5. **Check Connectivity**:
   - A-B connection via A-D-B (indirect)
   - A-E direct
   - A-C direct
   - B-D direct

## Cautions
- Assumes consistent toggle behavior for K1
- Depends on initial track configuration being accurate
- Does not account for potential rule exceptions from trajectory data

Current observations and environment feedback always override this skill.