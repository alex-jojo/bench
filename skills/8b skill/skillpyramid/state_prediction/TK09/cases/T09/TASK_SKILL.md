# Valve State Prediction (TK09)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve with a given comparison case, using fixed delta rules.

## Possible Strategies
1. Identify the valve (V3) and its connected tanks (C and D)
2. Compare C (10) and D (3) levels to confirm HIGH case (C > D)
3. Retrieve delta vector for V3-HIGH from rule table
4. Apply delta to all four tanks with zero-clamping

## Retrieved Lessons
- **Valve V3 (C-D):** For HIGH (C > D), the delta vector is [0, 0, -1, 0] (derived from inverse of LOW case rules)
- **Clamping Rule:** Negative values are set to 0
- **Simultaneous Application:** Deltas apply to all tanks even if not directly connected

## Execution Checklist
1. **Valve Identification:** Confirm action is V3 (connected to C and D)
2. **Comparison Case:** Verify C (10) > D (3) = HIGH
3. **Delta Vector:** Apply [0, 0, -1, 0] (C decreases by 1, others unchanged)
4. **Clamping:** Ensure all values ≥ 0
5. **Result:** Calculate next_state = [2, 1, 9, 3]

## Cautions
- **Rule Ambiguity:** No explicit rule for V3-HIGH in retrieved skills; inferred from inverse of LOW case
- **Clamping:** Ensure no negative values in final result
- **Generalization:** Rules may not apply to untested scenarios

Current observations and environment feedback always override this skill.