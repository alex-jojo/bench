# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, based on pre-defined comparison rules and fixed change patterns.

## Possible Strategies
1. Identify the valve's connected tanks (B & C for V2)
2. Confirm the comparison state (LOW means B < C)
3. Apply the fixed change pattern for V2-LOW: increase D by 1
4. Maintain other tanks unchanged
5. Clamp all values to zero if negative (not needed here)

## Retrieved Lessons
- Valve V2 with LOW comparison specifically increases tank D by 1
- Changes apply simultaneously to all affected tanks
- Non-connected tanks (like D for V2) follow specific rules in trajectory data

## Execution Checklist
- Verify valve is V2
- Confirm comparison is LOW (B=2 < C=4)
- Increase D from 5 → 6
- Leave A=5, B=2, C=4 unchanged
- Ensure no negative values (already non-negative)

## Cautions
- Only V2 is active; other valves remain closed
- Changes occur simultaneously for all affected tanks
- Always clamp values to zero if negative (not needed here)
- Rules are based on observed trajectories and may not generalize

Current observations and environment feedback always override this skill.