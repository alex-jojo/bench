# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press that toggles the assigned inspection pair's track

## Possible Strategies
Toggle the presence of the inspection pair's track (add if absent, remove if present) while maintaining all other tracks unchanged. This follows consistent patterns observed in multiple trajectories for K1 (AB), K2 (CD), and K3 (BE).

## Retrieved Lessons
- From state-prediction-r02-h03: Buttons consistently toggle their assigned pair's track (K1 toggles AB, K2 toggles CD, K3 toggles BE)
- From state-prediction-r02-h04: Observed in multiple steps that K1 removes AB when present and adds it when absent
- From state-prediction-r02-h07: Confirmed that K1 toggles AB directly in tested scenarios

## Execution Checklist
1. Identify the pressed button's inspection pair (K1 = AB)
2. Check if the pair's track exists in the current state
3. Toggle the track's presence (remove if present, add if absent)
4. Maintain all other tracks unchanged

## Cautions
- Same button may have different effects based on initial state (though toggle logic remains consistent)
- Some trajectories show anomalies (like K2 affecting BC instead of CD), but these are considered data inconsistencies rather than rule changes
- Always verify current track presence before toggling

Current observations and environment feedback always override this skill.