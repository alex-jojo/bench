---
name: valve-action-prediction-schema
description: |
  High-level schema for predicting tank level changes via valve actions, delegating to lower-level skills for specific delta vectors based on tank comparisons.
---

# Valve Action Prediction Schema

## Purpose
Define a generalized procedural framework for predicting tank level changes after opening a valve, leveraging lower-level skills that encapsulate specific valve-comparison case rules.

## When to Use
When determining the resulting tank levels after opening a specific valve (V1, V2, or V3), given the initial state of all four tanks. This schema orchestrates the use of lower-level skills to handle valve-specific delta rules.

## Inputs / Expected Context
- Current water levels in tanks [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Lower-level skills defining delta vectors for specific valve-comparison cases (e.g., `state-prediction-tk07-h01`, `state-prediction-tk07-h02`, etc.)

## Workflow
1. **Identify the valve** (V1, V2, or V3) to be opened.
2. **Compare the assigned tanks**:
   - V1: Compare A and B (HIGH, EQUAL, LOW)
   - V2: Compare B and C (HIGH, EQUAL, LOW)
   - V3: Compare C and D (HIGH, EQUAL, LOW)
3. **Delegate to a lower-level skill** to retrieve the delta vector based on the valve and comparison case.
4. **Apply the delta vector** to all four tanks simultaneously, clamping any negative values to zero.

## Verification
- Confirm that the correct lower-level skill is referenced for the observed comparison case.
- Ensure all tank levels are clamped to ≥0 after applying the delta vector.

## Constraints / Guardrails
- Only the specified valve is opened; other valves remain inactive.
- Delta vectors are valve-specific and must be retrieved from the appropriate lower-level skill.
- Negative tank levels are clamped to zero after applying changes.

## Output
A predicted state of all four tanks [A, B, C, D] after the valve is opened, based on the comparison case and delta vector from the corresponding lower-level skill.
