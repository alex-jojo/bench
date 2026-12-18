# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2 by analyzing pre-press connectivity and applying toggle rules to the CD inspection pair.

## Possible Strategies
1. Identify inspection pair from action (K2 → CD)
2. Classify pre-press relationship for CD
3. Apply toggle operation to CD track based on current state
4. Predict resulting track map after the change

## Retrieved Lessons
- **Button Toggle Inspection Track**: K2 toggles the CD track. If CD exists, pressing K2 removes it; if absent, it adds it.
- **Button Press Effects**: The same button always toggles its assigned track (CD for K2).
- **Relationship Classification**: Pre-press relationship is determined by track presence before the press.

## Execution Checklist
1. **Identify Inspection Pair**: K2 is assigned to CD.
2. **Check Track Presence**: CD is present in the initial track list.
3. **Classify Pre-Press Relationship**: Since CD exists, the pre-press relationship is **direct**.
4. **Apply Toggle Operation**: Pressing K2 removes CD from the track map.
5. **Predict Resulting Map**: The new track map excludes CD, retaining all other tracks: AB, AC, AD, BC, BD, CE, DE.

## Cautions
- Assumes toggle operation is applied to the exact inspection pair track (CD).
- Requires accurate pre-press connectivity analysis.
- No indirect effects on other tracks are considered beyond the inspection pair.

Current observations and environment feedback always override this skill.