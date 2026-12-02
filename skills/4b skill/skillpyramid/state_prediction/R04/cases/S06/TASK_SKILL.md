# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the current tracks and the inspection pair mapping.

## Possible Strategies
1. Identify the inspection pair for K2 (CD).
2. Check if CD exists in the current tracks.
3. Toggle CD's presence based on the button's effect.
4. Combine with existing tracks to form the final map.

## Retrieved Lessons
- **Toggle Rule**: Pressing K2 toggles the track between C and D. If CD is not present, it is added; if present, it is removed.
- **State Dependency**: The effect of K2 depends on whether CD is currently present.

## Execution Checklist
- **Current Tracks**: AB, AC, AE, BD, CE, DE.
- **CD Presence**: CD is not in the current tracks.
- **Button Action**: Pressing K2 adds CD (since it is not present).
- **Final Tracks**: AB, AC, AE, BD, CE, DE, CD.

## Cautions
- Button K2 may have different effects based on the current track state, but the problem states that the same button and relationship always select the same edit.
- Ensure CD is added as per the inspection pair mapping, even if other tracks are present.

Current observations and environment feedback always override this skill.