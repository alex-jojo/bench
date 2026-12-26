# Valve Action State Prediction for V3 LOW

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening valve V3 when the connected tanks (C and D) show a LOW comparison (C < D)

## Possible Strategies
1. Identify V3's connected tanks (C and D)
2. Confirm comparison state is LOW (C < D)
3. Apply rule: Increase B by 1, decrease D by 1
4. Maintain A and C levels unchanged
5. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk06-h04: "For V3, if C < D (LOW), increase B by 1 and decrease D by 1"
- From state-prediction-tk06-h08: "V3 LOW (C < D): B increases by 1, D decreases by 1"
- From valve-driven-state-prediction-pattern: Changes apply simultaneously to all tanks, with specific deltas per valve/comparison state

## Execution Checklist
1. Verify valve is V3
2. Confirm comparison state is LOW (C < D)
3. Apply delta changes:
   - B = B + 1
   - D = D - 1
   - A and C remain unchanged
4. Clamp any negative values to zero
5. Return [A, B, C, D] with updated values

## Cautions
- Only applies to V3 when C < D (LOW) - other states (EQUAL, HIGH) have different rules
- No evidence for multiple valve operations or edge cases beyond tested patterns
- Assume no other tank interactions beyond specified rules

Current observations and environment feedback always override this skill.