# Valve Delta Prediction for V2 EQUAL

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts water levels in four tanks after opening valve V2 with an EQUAL comparison case between connected tanks B and C.

## Possible Strategies
1. Confirm valve V2 is the active valve (controls B-C)
2. Verify comparison_case is EQUAL (B == C) from original before state
3. Retrieve delta vector for V2-EQUAL: [1, -1, 0, 1] (A↑1, B↓1, D↑1)
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- Use standardized delta vectors from valve-delta-rules for valve operations
- Apply delta to all tanks even if not directly controlled by the valve
- Clamp values to zero for negative results

## Execution Checklist
- Confirm valve is V2
- Verify B and C levels are equal in before state
- Apply delta [1, -1, 0, 1] to [A, B, C, D]
- Calculate next_state[i] = max(0, before[i] + delta[i])

## Cautions
- Ensure comparison_case is determined from original before state
- Verify delta vector matches valve-action and comparison_case
- Clamp values to zero even if not explicitly mentioned

Current observations and environment feedback always override this skill.