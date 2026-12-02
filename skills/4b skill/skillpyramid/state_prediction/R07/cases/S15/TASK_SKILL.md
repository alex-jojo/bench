# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 (BE pair) and classify BE's connectivity before the press.

## Possible Strategies
1. **Check current track status**: Verify if BE exists in the current track map.
2. **Apply K3 button press**: Toggle BE track (add if absent, remove if present).
3. **Validate new track configuration**: Confirm updated tracks after toggling.
4. **Classify BE pair connectivity**: Determine if BE is direct, indirect, or disconnected before the press.

## Retrieved Lessons
- **Track toggle logic**: K3 toggles the BE track (add/remove based on current state).
- **Connectivity classification**: Direct = track exists; indirect = connected via other tracks; disconnected = no path.
- **Button press consistency**: K3 affects only BE, though anomalies (e.g., unintended track changes) may occur.

## Execution Checklist
1. **Check current BE track status**:  
   - Current tracks include BE → BE is present (direct before press).
2. **Apply K3 button press**:  
   - Toggle BE track: Remove BE (since it exists).  
   - Updated tracks: AB, AD, AE, BC, BD, CD.
3. **Validate new track configuration**:  
   - Confirm BE is removed, other tracks remain unchanged.
4. **Classify BE pair connectivity before press**:  
   - BE is direct (track exists) → classification: **direct**.
   - After press, BE is removed but B and E remain connected via A-D-E or B-A-E → indirect, but this is not the classification before the press.

## Cautions
- Button press effects depend on current track state; verify track presence before toggling.
- Anomalies (e.g., unintended track changes) may occur, but K3 consistently toggles BE in this context.
- Classification is based on the state **before** the press, not after.