# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the toggle rule for K2.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Use track presence analysis to determine if CD is direct, indirect, or disconnected.
2. **Apply Toggle Operation**: Since K2 toggles CD, remove CD from the track set if it exists.
3. **Validate Result**: Confirm the new track configuration and connectivity states.

## Retrieved Lessons
- **K2 (CD) Toggle Rule**: Always removes the CD track when pressed (confirmed by trajectory observations).
- **Pre-Press Relationship Check**: CD is directly connected in the initial state (track CD is present).
- **Connectivity Analysis**: After removing CD, stations C and D remain connected via A (AC + AD) or E (CE + DE).

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, CE, DE
- **Action**: Press K2 (toggle CD)
- **Post-Press Tracks**: AB, AC, AD, BD, BE, CE, DE
- **Relationship Classification**: 
  - **Before Press**: Direct (CD track exists)
  - **After Press**: Indirect (connected via A or E)

## Cautions
- Assumes consistent toggle behavior for K2 (removes CD).
- Requires accurate initial relationship classification.
- Connectivity analysis must account for alternative paths (e.g., C-A-D or C-E-D).

Current observations and environment feedback always override this skill.