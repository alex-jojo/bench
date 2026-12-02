# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes in four tanks when a valve (V1/V2/V3) opens based on pre-defined comparison rules between connected tanks.

## Possible Strategies
1. Verify the comparison status between connected tanks (A-B for V1, B-C for V2, C-D for V3)
2. Apply V2's fixed adjustment pattern for LOW comparison: B increases by 1, C decreases by 1
3. Calculate new levels with overflow protection (clamp to zero)

## Retrieved Lessons
- V2 (B & C) LOW comparison: B increases by 1, C decreases by 1
- All changes happen simultaneously
- Levels are clamped to zero if negative

## Execution Checklist
- Confirm valve action is V2
- Verify initial comparison is LOW (B < C)
- Calculate new B = B+1, new C = C-1
- Check all tanks ≥ 0
- Output [A, B, C, D] with updates

## Cautions
- Only applies to V2 valve operations
- Assumes no external interference
- Does not handle EQUAL/HIGH cases for V2

Current observations and environment feedback always override this skill.