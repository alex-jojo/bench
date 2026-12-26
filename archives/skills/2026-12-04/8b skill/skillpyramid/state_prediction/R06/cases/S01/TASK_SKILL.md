# Track State Prediction Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the station pair's connectivity state (direct, indirect, or disconnected) before pressing a button, based on the current track map and inspection pair assignment.

## Possible Strategies
1. **Check Track Presence**: Verify if the direct track between the inspection pair exists in the current map.
2. **Evaluate Indirect Connectivity**: If the direct track is absent, determine if an indirect path exists through other tracks.
3. **Apply Toggle Rule**: Use the button's inspection pair to determine the track affected by the press, but focus on pre-press state analysis.

## Retrieved Lessons
- **Track Presence Evaluation**: Direct connections are determined by the presence of a direct track (e.g., CD in the initial state). If present, classification is "direct" regardless of indirect paths.
- **Toggle Rule**: Pressing a button toggles the track between its assigned stations. For K2 (CD), the initial state includes CD, so pressing K2 will remove it.
- **Indirect Connectivity**: Only relevant if the direct track is absent. In this case, CD is present, so indirect paths are irrelevant.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BD, CD, CE (from initial observation).
- **Inspection Pair**: K2 is assigned to CD.
- **Track Presence**: CD is present in the initial state.
- **Classification**: Direct (track exists between C and D).

## Cautions
- The classification is based solely on the pre-press state. After pressing K2, CD will be removed, altering connectivity.
- Ensure the initial track list is accurate; discrepancies may affect classification.
- The toggle rule applies to the inspection pair's track only, with no indirect effects on other tracks.

Current observations and environment feedback always override this skill.