# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2 and classify the pre-press relationship of the inspection pair CD.

## Possible Strategies
1. **Evaluate Pre-Press Relationship**: Use track presence analysis to determine if CD is direct, indirect, or disconnected.
2. **Apply K2 Rule**: Toggle the CD track based on its current presence.
3. **Compute Post-Press State**: Update the track configuration and verify connectivity.

## Retrieved Lessons
- **K2 (CD) Toggle Rule**: Pressing K2 adds CD if absent, removes it if present (state-prediction-r01-h07).
- **Pre-Press Classification**: CD is indirect if connected via other stations (state-prediction-r01-h14).
- **Track Presence Logic**: Use existing tracks to determine connectivity (state-prediction-r01-h17).

## Execution Checklist
1. **Verify Initial Tracks**: Confirm CD is absent from `["AB", "AC", "BC", "BD", "CE", "DE"]`.
2. **Classify CD Relationship**: 
   - C is connected to A/B via AC/BC.
   - D is connected to B/E via BD/DE.
   - C and D are connected through B → **Indirect**.
3. **Apply K2 Edit**: Add CD track (since it's absent).
4. **Final Track Map**: Original tracks + CD → `["AB", "AC", "BC", "BD", "CE", "DE", "CD"]`.

## Cautions
- Assumes K2 strictly toggles CD; no side effects on other tracks.
- Confirms CD's indirect status before press using existing connections (BC, BD).
- Final state includes CD as added by K2.

Current observations and environment feedback always override this skill.