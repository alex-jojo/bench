# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing inspection pairs and current track connectivity.

## Possible Strategies
1. Identify the inspection pair relationship (direct/indirect/disconnected) before the button press
2. Determine the button's track modification rule (add/remove) based on the relationship
3. Apply the modification to the current tracks
4. Predict the new track configuration and relationships

## Retrieved Lessons
- **K1 (AB)** toggles the direct track between A and B. If present, it removes it; if absent, it adds it (from state-prediction-r05-h15).
- **Relationship classification** is based on current track state: direct (track exists), indirect (connected via other tracks), or disconnected (no path exists) (from state-prediction-r05-h07).
- **Button effects** are consistent across states, targeting the inspection pair's direct connection (from state-prediction-r05-h04).

## Execution Checklist
1. **Check current tracks**: Confirm AB is present in the initial state.
2. **Classify relationship**: Since AB is directly connected, the relationship is **direct**.
3. **Apply button effect**: Pressing K1 removes the AB track.
4. **Predict new tracks**: After removal, tracks become AC, AD, AE, BD.

## Cautions
- Button effects are consistent but depend on the current track state.
- Always verify initial conditions before applying modifications.
- The relationship classification is critical for determining the edit's impact.

Current observations and environment feedback always override this skill.