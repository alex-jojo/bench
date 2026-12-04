# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, with classification of pre-press station relationships

## Possible Strategies
1. Identify the button's assigned station pair (K1=AB, K2=CD, K3=BE)
2. Check if the pair's track exists in the initial state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pre-press relationship (direct/indirect/disconnected)

## Retrieved Lessons
- Toggle mechanics: Buttons modify only their assigned pair's track (state-prediction-r02-h03)
- Initial state analysis: Verify presence/absence of target track before toggle (state-prediction-r02-h18)

## Execution Checklist
1. Confirm the button press (K1 in this case)
2. Check if AB track is present in the initial state
   - Current tracks include AB → it is present
3. Toggle AB track (remove it since it's present)
4. Maintain all other tracks unchanged
5. Classify pre-press AB relationship as "direct" (track exists)

## Cautions
- Some trajectories show inconsistent behavior (e.g., K1 modifying unrelated tracks)
- Always verify that only the assigned pair's track is modified
- Classification depends solely on pre-press state, not post-press changes

Current observations and environment feedback always override this skill.