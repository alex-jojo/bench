# Track Classification After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the station pair relationship classification (direct/indirect/disconnected) after a button press by analyzing track modifications and connectivity.

## Possible Strategies
1. **Determine Track State**: Check if the inspection pair track (AB for K1) exists in the current map state.
2. **Simulate Button Press**: Toggle the track (add if absent, remove if present) based on the inspection pair.
3. **Analyze Connectivity**: Evaluate the new connectivity state between the pair using existing tracks.

## Retrieved Lessons
- **Track Toggle Mechanism**: Pressing K1 toggles the AB track. Since AB is already present, it will be removed.
- **Relationship Classification**: After removing AB, check if A and B remain connected via other tracks (AC, AD, AE, BC, BD, BE, DE).

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, BD, BE, DE
- **Button Press (K1)**: Removes AB track
- **Post-Press Tracks**: AC, AD, AE, BC, BD, BE, DE
- **Connectivity Check**: A is connected to C, D, E; B is connected to C, D, E. A and B are connected via C/D/E (indirect)

## Cautions
- The classification after the press is **indirect** due to remaining connectivity through other stations.
- The classification **before** the press was **direct** (AB track existed).
Current observations and environment feedback always override this skill.