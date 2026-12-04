# Valve State Adjustment Planner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deterministic prediction of water levels after valve operation based on comparison states (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Identify valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare left and right tanks of the valve
3. Apply predefined adjustment pattern for the valve-comparison pair
4. Clamp negative values to zero

## Retrieved Lessons
- Valve V2 (B-C comparison) has confirmed rules:
  - EQUAL: Decrease A and C by 1 (from state-prediction-tk03-h10)
  - HIGH: Increase D by 1 (from state-prediction-tk03-h10, h19, h01)
- All changes occur simultaneously (from valve-comparison-adjustment-pattern)
- Negative levels must be clamped to zero (from multiple skills)

## Execution Checklist
1. Confirm valve is V2 and connected tanks are B (9) and C (5)
2. Determine comparison state: B (9) > C (5) → HIGH
3. Apply V2 HIGH rule: Increase D by 1, leave A, B, C unchanged
4. Calculate new levels: [4, 9, 5, 7+1=8]
5. Verify no negative values (all levels ≥ 0)

## Cautions
- Only V2 is active; other valves remain closed
- Changes are deterministic but depend on exact comparison state
- No rules exist for V2 when B < C (LOW) - this case would require additional data
- Always clamp negative values to zero after adjustments

Current observations and environment feedback always override this skill.