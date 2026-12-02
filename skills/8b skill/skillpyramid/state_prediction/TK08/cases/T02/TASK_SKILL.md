# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens based on comparisons between connected tanks. Each valve (V1-V3) has fixed adjustments for LOW, EQUAL, and HIGH comparisons.

## Possible Strategies
1. Identify tanks connected to the target valve (V1: A/B)
2. Compare levels of connected tanks (A vs B) using provided comparison type (HIGH)
3. Apply valve-specific level adjustments for HIGH comparison:
   - V1 (A & B): B increases by 1 when A > B
4. Enforce minimum zero constraint for all tanks

## Retrieved Lessons
- Valve effects are deterministic when comparison type is explicitly provided
- Only the specified valve's connected tanks are modified
- All adjustments occur simultaneously

## Execution Checklist
- Verify valve action matches connected tanks (V1 = A/B)
- Confirm comparison type matches pre-opening tank relationship (A > B)
- Apply V1's HIGH rule: B increases by 1
- Clamp all values to minimum zero
- Output final [A, B, C, D] levels

## Cautions
- Assumes comparison type is valid for the given tank levels
- Does not handle unresolved cases where comparison type might change during execution
- Only applies to the specified valve; other valves remain inactive

Current observations and environment feedback always override this skill.