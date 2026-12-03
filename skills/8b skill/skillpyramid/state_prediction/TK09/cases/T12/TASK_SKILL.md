# Predict Valve Effect on Tanks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve based on comparison rules and fixed level changes.

## Possible Strategies
1. Identify the connected tanks for the specified valve (V1: A & B, V2: B & C, V3: C & D)
2. Compare the levels of the connected tanks to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the fixed level changes for the valve's comparison state
4. Clamp all tank levels to zero if negative after changes

## Retrieved Lessons
- Valve V3 (C & D) with LOW comparison (C < D) increases D by 1
- Only the specified valve's effect is applied; other valves remain inactive
- Changes apply simultaneously to all affected tanks
- Tank levels cannot go below zero

## Execution Checklist
- Verify the valve is V3
- Confirm the comparison is LOW (C < D)
- Increase D by 1
- Ensure all levels remain non-negative

## Cautions
- Assumes the comparison state is accurately determined
- Only applies the specified valve's effect; no other valves are activated
- Changes are applied simultaneously to all affected tanks
- Levels are clamped to zero if negative

Current observations and environment feedback always override this skill.