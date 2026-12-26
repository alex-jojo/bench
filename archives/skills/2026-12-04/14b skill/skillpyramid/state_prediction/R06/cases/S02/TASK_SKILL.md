# Track State Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button K2 (CD pair) in a 5-station track system

## Possible Strategies
1. Identify the target track for K2 (CD)
2. Check if CD exists in the initial state
3. Toggle CD's presence (remove if present, add if absent)
4. Classify the pre-press relationship between C and D

## Retrieved Lessons
- From state-prediction-r06-h18: Buttons toggle the track between their inspection pair stations (K2 toggles CD)
- From state-prediction-r06-h04: When CD was absent, K2 added CD; when present, it removed CD
- From state-prediction-r06-h17: Button actions directly affect the inspection pair's track when present

## Execution Checklist
1. Confirm initial tracks contain CD (present in [AB, AC, AD, BD, BE, CD, CE])
2. Apply toggle rule: Remove CD since it's present
3. Maintain all other tracks unchanged
4. Classify CD pair before press: Direct (track CD exists)

## Cautions
- Verify if the button action adds/removes based on current state, not assume default behavior
- Some trajectories show inconsistent effects for K2, but the problem states "same button and relationship always select the same edit"
- Ensure no other tracks are modified besides the inspection pair's track

Current observations and environment feedback always override this skill.