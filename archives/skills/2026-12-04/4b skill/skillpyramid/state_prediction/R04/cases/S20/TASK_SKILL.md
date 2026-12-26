# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the current tracks and the button's effect on the inspection pair CD.

## Possible Strategies
1. **Identify the inspection pair for K2 (CD)** and determine if the track exists in the current map.
2. **Toggle the track between C and D** based on the button's effect (add if absent, remove if present).
3. **Classify the pair CD before the press** as direct, indirect, or disconnected based on current connections.

## Retrieved Lessons
- **Toggle Rule**: Pressing K2 toggles the track between C and D. If CD is not present, it is added; if present, it is removed.
- **Indirect Connection**: CD is indirectly connected via stations E (C-E-D) or B (C-B-D), but no direct track exists.

## Execution Checklist
1. **Check current tracks**: CD is not present in the initial state (AB, AC, AD, AE, BC, BD, CE, DE).
2. **Classify CD before press**: 
   - **Direct**: No direct track (CD not in tracks).
   - **Indirect**: Connected via E (C-E-D) or B (C-B-D).
   - **Classification**: Indirect.
3. **Apply K2 action**: Add CD to the track map since it is not present.
4. **Generate final track map**: Include all original tracks plus CD.

## Cautions
- The same button may have different effects in other states, but this instance assumes consistency.
- Ensure the final track map includes all original tracks plus/minus CD based on the toggle rule.
- Current observations and environment feedback always override this skill.