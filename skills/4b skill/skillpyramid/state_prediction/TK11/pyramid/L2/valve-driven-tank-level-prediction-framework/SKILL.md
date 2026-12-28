---
name: valve-driven-tank-level-prediction-framework
description: |
  A high-level abstraction that composes lower-level skills to predict tank level changes based on valve operations and comparison cases.
---

# Valve-Driven Tank Level Prediction Framework

## Purpose
A reusable pattern for predicting tank level changes by applying valve-specific rules based on comparisons between assigned tanks, leveraging lower-level skills for specific valve and comparison case logic.

## When to Use
- When a valve (V1: A/B, V2: B/C, V3: C/D) is activated and its effect depends on the comparison between its assigned tanks.
- For tasks requiring simultaneous tank level updates based on valve-specific rules and comparison cases.

## Inputs / Expected Context
- Current tank levels [A, B, C, D].
- Active valve (V1, V2, or V3).
- Comparison between assigned tanks (EQUAL, HIGH, LOW).

## Workflow
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW).
3. **Apply Delta Vector**: Use lower-level skills (e.g., `state-prediction-tk11-h01`–`h20`) to retrieve the delta vector for the valve and comparison case.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Verification
- Confirm that tank levels are updated according to the valve's rules and comparison case.
- Validate that delta vectors are applied consistently across all tanks.

## Constraints / Guardrails
- Delta vectors must be -1, 0, or +1 for each tank.
- Updates are applied simultaneously, with clamping to zero if negative.
- Rules for untested comparison cases (e.g., V2 EQUAL, V3 LOW) are not specified and require further evidence from lower-level skills.

## Output
Predicted tank levels [A', B', C', D'] after applying the valve's rules based on the comparison case.
