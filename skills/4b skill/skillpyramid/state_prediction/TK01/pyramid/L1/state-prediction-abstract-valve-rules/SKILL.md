---
name: state-prediction-abstract-valve-rules
description: |
  High-level pattern for predicting tank levels based on valve actions and comparison cases.
---

# State Prediction Using Valve Rules

## Purpose
Provide a reusable framework for predicting tank levels by applying valve-specific delta vectors based on comparison cases.

## When to Use
When predicting tank states in systems with valve-controlled tanks and comparison-based delta rules.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve action (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) for the valve's assigned tanks

## Workflow
1. **Identify Valve**: Determine the active valve (V1: A/B, V2: B/C, V3: C/D).
2. **Compare Tanks**: Evaluate the comparison case (HIGH, EQUAL, LOW) for the valve's assigned tanks.
3. **Apply Delta Vector**: Use predefined rules to get the delta vector for the valve and comparison case.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.
5. **Output Result**: Return the updated tank levels after processing the valve action.

## Verification
- Ensure delta vectors are applied consistently across all tanks.
- Validate that negative tank levels are clamped to zero.
- Confirm that the final state matches expected outcomes for tested cases.

## Constraints / Guardrails
- Delta vectors are determined by valve and comparison case, not tank identities.
- Updates apply simultaneously to all tanks, even if only two are involved.
- Negative values are clamped to zero, not allowed to go below zero.

## Output
Updated tank levels [A, B, C, D] after applying the valve's delta vector based on the comparison case.
