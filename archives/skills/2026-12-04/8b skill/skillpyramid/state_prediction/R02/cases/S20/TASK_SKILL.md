# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and classify station relationships (direct/indirect/disconnected) after a button press using inspection pair toggling logic.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K2: CD)
2. Check current track state for CD
3. Apply toggle operation to add/remove CD track
4. Analyze connectivity between C and D before the toggle

## Retrieved Lessons
- **track-toggle-and-connectivity-classification**: Handles track modification and classification logic
- **state-prediction-r02-h09**: Button press toggles inspection pair tracks
- **state-prediction-r02-h06**: Connectivity classification depends on pre-press map state

## Execution Checklist
1. **Identify Target Track**: K2 corresponds to CD inspection pair
2. **Check Current State**: CD is not in current tracks [AB, AC, AD, AE, BC, BD, CE, DE]
3. **Apply Toggle**: Add CD track (absent)
4. **Classify Before Press**: 
   - No direct track (CD absent)
   - Indirect path exists via A (C-A-D) or B (C-B-D) or E (C-E-D)
   - Classification: **indirect**
5. **Final Track Map**: Add CD to current tracks → [AB, AC, AD, AE, BC, BD, CE, DE, CD]

## Cautions
- Assumes button press strictly toggles inspection pair tracks
- Classification depends solely on map state before toggle
- No parallel tracks assumed
- Current observation overrides all predictions

Current observations and environment feedback always override this skill.