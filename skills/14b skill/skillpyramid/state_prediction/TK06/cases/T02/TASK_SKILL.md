# Valve Action Prediction for TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening valve V2 when the comparison between B and C is LOW (B < C)

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Confirm LOW case (B=2 < C=4)
3. Apply delta vector from rule tables: [+1, 0, -1, -1]
4. Clamp negative values to zero

## Retrieved Lessons
- From state-prediction-tk06-h08: V2 LOW case uses [+1, 0, -1, -1] delta
- From state-prediction-tk06-h05: Confirmed V2 LOW case applies this pattern
- From valve-action-rules-based-on-tank-comparison-cases: Delta application must be simultaneous with clamping

## Execution Checklist
1. Confirm valve is V2 (assigned to B and C)
2. Verify comparison case: B=2 < C=4 (LOW)
3. Apply delta vector:
   - A: 5 + 1 = 6
   - B: 2 + 0 = 2
   - C: 4 - 1 = 3
   - D: 0 - 1 = 0 (clamped from -1)
4. Validate all levels ≥ 0

## Cautions
- Only V2 is active; other valves remain closed
- Delta application must be simultaneous across all tanks
- Negative values must be explicitly clamped to zero
- This solution assumes the rule table from state-prediction-tk06-h08 is authoritative

Current observations and environment feedback always override this skill.