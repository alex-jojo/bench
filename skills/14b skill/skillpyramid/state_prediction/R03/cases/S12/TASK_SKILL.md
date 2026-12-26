# Track Modification Logic for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD inspection pair) based on the pre-press relationship classification (direct/indirect/disconnected).

## Possible Strategies
1. Classify the pre-press relationship between C and D
2. Apply the rule-based edit for K2 based on this classification
3. Preserve all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r03-h02: K2 removes tracks connected to C/D when CD is indirect (e.g., BD)
- From track-modification-abstract-r03: Direct relationships trigger removal of the inspection pair's track
- From state-prediction-r03-h05: K2 removes BD when CD is disconnected

## Execution Checklist
1. **Classify CD relationship**:
   - Direct: CD track exists (current tracks include CD)
   - Indirect: CD not directly connected but connected via other stations
   - Disconnected: No path between C and D

2. **Apply K2 edit**:
   - If **direct**: Remove CD track (based on K3's direct removal pattern)
   - If **indirect**: Remove a track connected to C or D (e.g., BD)
   - If **disconnected**: Add a track connecting C or D to another station (e.g., CD)

3. **Preserve all other tracks** unchanged

## Cautions
- No explicit rule exists for K2 when CD is direct, but pattern inference suggests CD removal
- Relationship classification must be accurate (current tracks include CD → direct)
- Assumes consistent rule application for K2 across states

Current observations and environment feedback always override this skill.