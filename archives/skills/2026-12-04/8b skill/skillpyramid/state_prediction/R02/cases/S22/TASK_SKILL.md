# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and connectivity classification (direct/indirect/disconnected) for a station pair after pressing a button, based on pre-press state and inspection pair rules.

## Possible Strategies
1. **Identify Target Track**: Determine the track affected by the button press using `inspection_pairs` (K3 → BE).
2. **Pre-Press Connectivity Check**: Classify BE's relationship before the toggle using current tracks.
3. **Simulate Toggle**: Remove BE from tracks since it exists in the current state.
4. **Post-Press Validation**: Confirm no unintended track modifications and recheck connectivity for BE.

## Retrieved Lessons
- **Track Toggling**: K3 toggles BE (remove if present, add if absent) per `track-toggle-and-connectivity-classification`.
- **Pre-Press Classification**: BE is directly connected before the press due to existing track.
- **Connectivity Analysis**: After removing BE, B-E remains connected via A (B-A-E) → indirect path.

## Execution Checklist
- **Current Tracks**: AB, AE, BC, BD, BE, CE, DE
- **Button Press**: K3 (BE)
- **Track Toggle**: Remove BE → New Tracks: AB, AE, BC, BD, CE, DE
- **Pre-Press Classification**: Direct (BE track exists)
- **Post-Press Classification**: Indirect (B-E connected via A)
- **Validation**: No other tracks modified; connectivity logic verified

## Cautions
- Only modify BE track; other tracks remain unchanged.
- Classification depends solely on pre-press state.
- Ensure no cascading connectivity changes affect other pairs.

Current observations and environment feedback always override this skill.