# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) and classify the state of the CD pair before the press.

## Possible Strategies
1. **Identify the track associated with K2**: K2 corresponds to the CD pair.
2. **Check current state of CD**: Determine if CD is present in the initial tracks.
3. **Toggle CD's presence**: Remove CD if it exists, or add it if it doesn't.
4. **Classify CD's state**: Determine if CD is direct, indirect, or disconnected based on the initial track configuration.

## Retrieved Lessons
- **Toggle Logic**: Pressing K2 toggles the presence of the CD track (state-prediction-r03-h03).
- **Inspection Pair Mapping**: K2 is explicitly tied to CD (inspection_pairs: {"K2": "CD"}).
- **State Classification**: Direct connection exists if CD is present; indirect if connected via other stations; disconnected otherwise (state-prediction-r03-h08).

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, DE (CD is present).
- **Toggle CD**: Remove CD (since it is present).
- **New Tracks**: AB, AC, AD, BD, BE, DE.
- **Classify CD Before Press**: Direct (track exists between C and D).

## Cautions
- **Button Consistency**: K2 only affects CD, as per the problem's constraint that the same button and relationship always select the same edit.
- **State Dependency**: The toggle action depends on the current track state. If CD is absent, pressing K2 would add it.
- **Classification Rules**: Verify that CD is directly connected (present) before the press, not indirectly via other stations.

Current observations and environment feedback always override this skill.