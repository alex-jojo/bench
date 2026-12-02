# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparison rules between connected tanks. 

## Possible Strategies
1. Verify comparison status between assigned tanks (EQUAL/LOW/HIGH)
2. Apply V1's fixed four-tank change pattern for EQUAL comparison
3. Enforce non-negative level constraints

## Retrieved Lessons
- For V1 (A & B) with EQUAL comparison: A increases by 1, B decreases by 1. Other tanks remain unchanged.

## Execution Checklist
- Confirm current levels: [9, 9, 7, 9]
- Identify valve action: V1
- Apply EQUAL rule for V1: A+1, B-1
- Calculate new levels: [10, 8, 7, 9]
- Verify all values are non-negative

## Cautions
- Ensure simultaneous adjustments for all tanks
- Maintain non-negative constraints
- Only apply V1's rules - other valves remain inactive

Current observations and environment feedback always override this skill.