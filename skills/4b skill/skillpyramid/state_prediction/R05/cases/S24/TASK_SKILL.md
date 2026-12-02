# Predict Track Map After Pressing K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the station pair BE before the press.

## Possible Strategies
1. **Identify K3's Effect**: Determine whether pressing K3 adds or removes the track between B and E. 
2. **Update Tracks**: Modify the track map based on K3's effect.
3. **Classify Connectivity**: Check if B and E are directly connected, indirectly connected, or disconnected before the press.

## Retrieved Lessons
- **Button Effect Consistency**: Pressing K3 toggles the track between B and E. If BE is present, it is removed; if absent, it is added.
- **Track Analysis**: After pressing K3, verify connectivity between B and E using remaining tracks.

## Execution Checklist
1. **Current Tracks**: Before pressing K3, the tracks include BE (direct connection between B and E).
2. **Button Press Effect**: Pressing K3 removes BE (since it is already present).
3. **Post-Press Tracks**: After removal, remaining tracks are AB, AC, AE, BC, BD, CD, CE, DE.
4. **Connectivity Check**: B and E are still connected via A (B-A-E), C (B-C-E), or D (B-D-E), so they remain indirectly connected.

## Cautions
- **Button Consistency**: The same button (K3) always toggles the track between B and E, regardless of current state.
- **Connectivity Variability**: After removing BE, B and E are indirectly connected, so classification must reflect this.
- **Environmental Feedback**: Current observations override any precomputed rules.

Current observations and environment feedback always override this skill.