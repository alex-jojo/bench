# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and connectivity classification (direct/indirect/disconnected) for station pair AB after pressing K1, considering the initial track state and deterministic track toggle behavior.

## Possible Strategies
1. Apply the track-toggle-mechanism to K1 (AB pair) to remove the existing AB track
2. Analyze remaining tracks for alternative paths between A and B
3. Classify connectivity based on direct/indirect/disconnected criteria

## Retrieved Lessons
- **Track Toggle Mechanism**: K1 toggles AB track (removes it from current state)
- **Connectivity Analysis**: After AB removal, check for indirect paths through AC/AD/AE and BD/BE/CE/DE
- **Classification Logic**: 
  - Direct: AB track exists
  - Indirect: Alternative paths exist (e.g., A-D-B or A-E-B)
  - Disconnected: No paths exist

## Execution Checklist
1. Confirm initial track state contains AB (yes, per observation)
2. Apply K1 button press to toggle AB track (removal)
3. Verify remaining tracks: AC, AD, AE, BD, BE, CE, DE
4. Check for indirect paths:
   - A connected to D (AD) and D connected to B (BD)
   - A connected to E (AE) and E connected to B (BE)
5. Classify AB as **indirect** (connected via D or E)
6. Confirm no other track modifications (only AB is toggled)

## Cautions
- Assumes deterministic track toggle behavior (AB removed)
- Requires accurate initial track state verification
- Does not account for potential changes to non-inspection pair tracks
- Classification depends on full map state analysis

Current observations and environment feedback always override this skill.