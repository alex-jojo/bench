# Track Map Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and connectivity state after pressing K3, focusing on the BE inspection pair.

## Possible Strategies
1. Analyze current track configuration to determine pre-press relationship for BE
2. Apply K3's toggle rule to the BE track
3. Predict resulting track map and connectivity state

## Retrieved Lessons
- **BE Pre-Press Relationship**: Using track-presence-and-connectivity-checker confirms BE is indirectly connected via C (BC-CE path)
- **K3 Toggle Rule**: Pressing K3 adds BE track when absent
- **Connectivity Logic**: Tracks are undirected (BE = EB), and indirect connections persist even with direct track additions

## Execution Checklist
- **Verify Current Tracks**: Confirm BE is absent from [AB, AC, AD, AE, BC, CE, DE]
- **Check Indirect Path**: Confirm B-C-E connection exists through BC and CE
- **Apply K3 Edit**: Add BE track (since it's absent)
- **Post-Press Classification**: BE becomes direct, but indirect path remains

## Cautions
- Ensure no other track modifications affect connectivity
- Account for undirected track properties (AB = BA)
- Verify indirect paths through all possible station connections

Current observations and environment feedback always override this skill.