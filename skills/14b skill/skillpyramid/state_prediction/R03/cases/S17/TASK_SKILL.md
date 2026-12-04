# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press (K1, K2, K3) that toggles the inspection pair's track state based on their pre-press relationship (direct/indirect/disconnected).

## Possible Strategies
1. Classify the pre-press relationship between the inspection pair's stations.
2. Toggle the track between the pair if direct, or a connected track if indirect/disconnected.
3. Preserve all other tracks unchanged.

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggling depends on pre-press relationship between stations.
- **state-prediction-r03-h03**: Button effects depend on station relationship state (e.g., K1 removes BE when AB is indirect).
- **state-prediction-r03-h19**: Predict track changes based on pre-press station relationships (e.g., K1 toggles AB directly if present).

## Execution Checklist
1. Identify the inspection pair assigned to the pressed button (K1 → AB).
2. Determine the pre-press relationship between A and B:
   - **Direct**: Track AB exists (current state: AB is present).
3. Toggle the track between the pair (AB) by removing it (since it's present).
4. Maintain all other tracks (AC, AD, AE, BC, BD, BE, CE) unchanged.

## Cautions
- Same button may have different effects in different initial states; must always assess pre-press relationship first.
- This skill assumes the toggle logic from retrieved skills applies consistently to the current state.

Current observations and environment feedback always override this skill.