# Predict Track Change After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE pair) and classify the BE pair's relationship (direct/indirect/disconnected) based on the current track configuration.

## Possible Strategies
1. **Check Current Track State**: Verify if the BE track exists in the current map.
2. **Toggle Track Presence**: Press K3 to add or remove the BE track, based on its current presence.
3. **Classify Pair Relationship**: Determine if BE is direct (track exists), indirect (connected via other stations), or disconnected (no route exists).

## Retrieved Lessons
- **Button-Pair Toggling**: Pressing K3 (BE) toggles the presence of the BE track (confirmed by trajectory H12 and H08).
- **State-Dependent Effects**: The button's effect depends on the current track configuration (e.g., adding BE when absent, removing BC when present).
- **Connectivity Classification**: Before pressing K3, BE is disconnected (no direct track, no indirect path via current tracks).

## Execution Checklist
1. **Current Track Check**: 
   - Before pressing K3, BE is **not present** in the track list [AB, AD, BC, BD, CE, DE].
2. **Track Toggling**: 
   - Pressing K3 adds the BE track (toggles from absent to present).
3. **Post-Press Analysis**: 
   - **BE Track Presence**: Now present (direct connection between B and E).
   - **Indirect Path Check**: B is connected to C/D, E is connected to C/D. With BE added, B and E are directly connected.
   - **Classification**: BE is now **direct** (direct track exists).

## Cautions
- **Button Consistency**: K3 always toggles the BE track, but other track modifications (e.g., removing BC) may occur in complex states.
- **Connectivity Analysis**: Full graph analysis is required to confirm indirect connections (e.g., B→C→E via CE and BC).
- **State Dependency**: Button effects may vary based on the current track configuration, requiring careful state checks.

Current observations and environment feedback always override this skill.