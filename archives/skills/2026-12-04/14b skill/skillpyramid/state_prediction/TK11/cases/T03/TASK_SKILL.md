# Valve Action Prediction for V2 (EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels [A, B, C, D] after opening valve V2 when the comparison between B and C is EQUAL.

## Possible Strategies
1. Identify valve V2's assigned tanks (B and C)
2. Confirm the comparison state is EQUAL (B = C)
3. Apply the rule: A increases by 1, B decreases by 1, D increases by 1 (C remains unchanged)
4. Clamp any negative values to 0

## Retrieved Lessons
- From **state-prediction-tk11-h02**: When V2 is opened and B=C (EQUAL), A increases by 1, B decreases by 1, D increases by 1 (e.g., [4,3,3,3] → [5,2,3,4]).
- From **valve-action-rules-based-on-tank-comparisons**: All changes occur simultaneously, with non-negative clamping.

## Execution Checklist
1. Verify initial levels [A, B, C, D] = [5, 1, 1, 1]
2. Confirm comparison state: B (1) = C (1) → EQUAL
3. Apply changes:
   - A = 5 + 1 = 6
   - B = 1 - 1 = 0
   - C = 1 (unchanged)
   - D = 1 + 1 = 2
4. Clamp values: All results ≥ 0 (valid)
5. Final levels: [6, 0, 1, 2]

## Cautions
- This rule applies only to V2's EQUAL state (B=C). Other states (HIGH/LOW) require different rules.
- No retrieved skill explicitly defines V2's EQUAL case, but **state-prediction-tk11-h02** provides the only trajectory-based evidence for this scenario.
- If B or C would drop below 0, clamp to 0 (though not needed here).

Current observations and environment feedback always override this skill.