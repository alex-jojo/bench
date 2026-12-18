# Track Relationship Classification Before Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the relationship (direct, indirect, disconnected) between inspection pair stations **before** applying a track toggle, using the current map state.

## Possible Strategies
1. Confirm the inspection pair (BE for K3)
2. Check if the direct track (BE) exists in the current map state
3. If the direct track exists → classify as direct
4. If absent, check for indirect connections through other tracks
5. If no indirect path exists → classify as disconnected

## Retrieved Lessons
- **toggle-inspection-pair-track**: Only affects the track directly specified by the inspection pair
- **state-prediction-r07-h01**: Relies on track presence checks before toggling
- **state-prediction-r07-h08**: Uses indirect path verification when direct track is absent

## Execution Checklist
- **Current Tracks**: AB, AC, AE, BC, BD, BE, CD, CE, DE
- **Inspection Pair**: BE (assigned to K3)
- **Direct Track Check**: BE is explicitly present in the current tracks
- **Pre-Press Relationship**: Direct (track exists between B and E)

## Cautions
- Assumes the inspection pair's track is the only modified element
- Requires verifying the current map state before any modifications
- Does not account for potential indirect connections in the pre-press state

Current observations and environment feedback always override this skill.