# Track Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and connectivity classification of an assigned station pair after a button press, considering track toggling and network state changes.

## Possible Strategies
1. **Verify Initial Track State**: Confirm the presence/absence of the track for the inspection pair (CD in this case).
2. **Apply Button Press Effect**: Toggle the track between the inspection pair stations (add CD if absent, remove if present).
3. **Classify Connectivity**: Evaluate the relationship between the stations after the track modification using network connectivity rules.

## Retrieved Lessons
- **Track Toggle Rule**: Pressing a button toggles the track between its assigned stations (K2 toggles CD). 
- **Connectivity Classification**: Direct connection exists if the track is present; indirect if no direct track exists but stations are connected via other tracks; disconnected otherwise.
- **Initial State Analysis**: CD is absent in the current tracks, so pressing K2 adds it.

## Execution Checklist
- **Initial Track Check**: Confirm CD is absent from current tracks (AB, AC, AD, AE, BC, BD, CE, DE).
- **Apply Toggle**: Press K2 to add CD track.
- **Post-Press Classification**: CD now has a direct track, so classification is "direct".

## Cautions
- Assumes consistent button behavior across states; requires careful network analysis after track modification.
- Ensure no other tracks are altered beyond the inspection pair's toggle.
- Verify that indirect paths are not incorrectly inferred due to track additions.

Current observations and environment feedback always override this skill.