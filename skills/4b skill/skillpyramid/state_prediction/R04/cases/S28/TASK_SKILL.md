# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, which toggles the track between stations C and D based on their current state.

## Possible Strategies
1. **Identify the inspection pair for K2**: The pair is CD.
2. **Check if the CD track is currently present**: In the initial state, CD is not present.
3. **Toggle the CD track's presence**: Since CD is absent, pressing K2 adds it.
4. **Verify the updated track map**: Confirm that CD is now present and other tracks remain unchanged.

## Retrieved Lessons
- **Toggle Rule**: Pressing K2 toggles the track between C and D. If CD is not present, it is added; if present, it is removed.
- **State Dependency**: The effect of K2 depends on whether CD is already present. In the initial state, CD is absent, so it is added.
- **Indirect Connection**: Before pressing K2, C and D are connected via B (C-B-D), making their relationship indirect.

## Execution Checklist
- **Check current tracks**: Confirm CD is not in the initial list (AB, AD, AE, BC, BD, BE, CE, DE).
- **Toggle CD**: Add CD to the track map.
- **Verify classification**: Before pressing K2, CD is classified as indirect (connected via B). After pressing, CD is direct.

## Cautions
- **Button Consistency**: While the same button (K2) should toggle CD, the environment may have edge cases where other tracks are affected. However, the primary action is to toggle CD.
- **State Dependency**: The outcome depends on the current state of the map. If CD were already present, it would be removed.
- **Classification Accuracy**: Ensure that the classification of CD before the press is correct (indirect) based on existing tracks.

Current observations and environment feedback always override this skill.