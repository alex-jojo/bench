# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) and classify the relationship of stations CD.

## Possible Strategies
1. Identify the inspection pair for K2 (CD).
2. Check if the track CD exists in the current map.
3. Toggle the presence of CD based on the button's rule.
4. Classify the relationship of CD (direct, indirect, or disconnected).

## Retrieved Lessons
- **K2 (CD) toggles the presence of track CD** (state-prediction-r12-h12).
- **Button effects depend on the current state** (state-prediction-r12-h09).
- **Track addition/removal follows inspection pairs** (state-prediction-r12-h13).

## Execution Checklist
- **Current tracks**: AC, AE, BC, BD, BE, CE, DE (CD is absent).
- **Press K2 (CD)**: Add CD (since it is not present).
- **Classify CD**: Direct (track CD is now present).

## Cautions
- Button effects may depend on prior state; verify track presence before toggling.
- Ensure no conflicting tracks are added/removed due to overlapping pairs.
- The classification must align with the presence/absence of direct tracks.

Current observations and environment feedback always override this skill.