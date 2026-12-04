# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press affecting an inspection pair

## Possible Strategies
Toggle the track between the inspection pair stations, removing it if present or adding if absent, while maintaining all other tracks. This follows the consistent rule observed in multiple trajectories, despite some conflicting examples in retrieved skills.

## Retrieved Lessons
- From state-prediction-r10-h19: When the inspection pair is directly connected (track present), pressing the button removes the track between them.
- From state-prediction-r10-h12: Button presses toggle the track between the assigned pair stations.
- From state-prediction-r10-h04: Most steps align with the toggle rule for inspection pairs, though some steps show inconsistencies that may be data errors.

## Execution Checklist
1. Identify the inspection pair from the action (K3 → BE)
2. Check if the pair's track exists in the current state (BE is present)
3. Toggle the track's presence (remove BE)
4. Maintain all other tracks unchanged (AB, AE, BC, BD, CD, CE, DE remain)

## Cautions
- Same action may have different effects in different states; must verify current track presence before toggling
- Some trajectories show inconsistencies where unrelated tracks are modified, but the problem statement restricts button presses to the inspection pair track
- Conflicting examples in retrieved skills suggest potential data errors or untested behaviors, but the toggle rule is the most consistent

Current observations and environment feedback always override this skill.