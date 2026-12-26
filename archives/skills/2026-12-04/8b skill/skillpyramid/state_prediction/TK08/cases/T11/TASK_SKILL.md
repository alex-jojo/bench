# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens based on comparisons between connected tanks. Each valve (V1-V3) has fixed adjustments for LOW, EQUAL, and HIGH comparisons.

## Possible Strategies
1. Identify valve's connected tanks (V1=A-B, V2=B-C, V3=C-D)
2. Compare levels per specified comparison (LOW/EQUAL/HIGH)
3. Apply valve's fixed change rules for the comparison
4. Clamp negative values to zero

## Retrieved Lessons
- V1 (A & B) has specific rules for HIGH comparisons: when A > B, B increases by 1
- All changes happen simultaneously
- Values below zero are clamped to zero
- Only the specified valve is active

## Execution Checklist
- Verify valve is V1 (connected to A and B)
- Confirm comparison is HIGH (A > B)
- Increase B by 1 (from 5 to 6)
- Keep A unchanged (remains 7)
- Maintain C and D at original levels (7 and 6)
- Ensure all values are non-negative

## Cautions
- Only applies to V1's specific rule for HIGH comparisons
- Does not affect other tanks not connected to V1
- Assumes correct comparison terminology (HIGH requires A > B)
- No other valves are active

Current observations and environment feedback always override this skill.