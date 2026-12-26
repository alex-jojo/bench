# Track Toggle Classification for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the connectivity state (direct, indirect, disconnected) of the station pair CD before pressing K2, based on the current track map and toggle rules.

## Possible Strategies
1. Verify the pre-press state of the inspection pair CD
2. Analyze existing tracks for indirect connections between C and D
3. Apply K2's toggle action while preserving other tracks

## Retrieved Lessons
- **track-toggle-classification**: Use the current track map to determine connectivity. Since CD is absent, check if other tracks create an indirect path (e.g., C-A-D or C-B-D).

## Execution Checklist
- Confirm CD is not in the current tracks [AB, AC, AD, BC, BD, CE, DE]
- Verify indirect paths exist through shared connections (A/B/E)
- Ensure no direct track exists between C and D
- Apply K2 toggle to add CD track while keeping other tracks unchanged

## Cautions
- The classification is based solely on pre-press state, not post-press outcome
- Other tracks (AB, AC, AD, BC, BD, CE, DE) must remain unchanged during this analysis
- Indirect paths require at least one alternate route through other stations

Current observations and environment feedback always override this skill.