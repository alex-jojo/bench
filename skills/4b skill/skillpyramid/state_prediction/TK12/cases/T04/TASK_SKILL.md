# Valve Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve, based on pre-defined rules for each valve and comparison case.

## Possible Strategies
1. Identify the target valve (V1, V2, or V3) from the action parameter.
2. Determine the comparison case (HIGH, EQUAL, LOW) between the tanks assigned to the valve.
3. Retrieve the fixed delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **valve-rule-abstract-pattern**: Framework for applying valve rules consistently across different comparison cases.
- **state-prediction-tk12-h11**: Strategy for mapping comparison outcomes to valve-specific delta rules (e.g., V1 in LOW case uses delta [-1, 0, +1, 0]).
- **state-prediction-tk12-h18**: Evidence that specific valve rules (e.g., V1 with LOW comparison) produce predictable delta vectors.

## Execution Checklist
1. **Identify valve**: Extract "action" from the input (e.g., "V1").
2. **Determine comparison case**: Compare the two tanks assigned to the valve:
   - For V1 (A/B): Compare `before[0]` and `before[1]`
   - For V2 (B/C): Compare `before[1]` and `before[2]`
   - For V3 (C/D): Compare `before[2]` and `before[3]`
   - Use "HIGH", "EQUAL", or "LOW" based on which tank is larger (or equal).
3. **Retrieve delta vector**: Use the rule table to find `delta = rules[action][comparison_case]`. For this case:
   - Valve V1, comparison LOW → delta [-1, 0, +1, 0]
4. **Apply delta**: Calculate new levels as `next_state[i] = max(0, before[i] + delta[i])` for all four tanks.

## Cautions
- Ensure the delta vector is correctly retrieved from the rule table for the specified valve and comparison case.
- Clamp all tank levels to zero if any calculation results in a negative value.
- This skill assumes the rule table is available and consistent with the benchmark's defined rules.
- Current observations and environment feedback always override this skill.