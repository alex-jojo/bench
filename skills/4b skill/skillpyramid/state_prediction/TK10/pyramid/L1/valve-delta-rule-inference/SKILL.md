---
name: valve-delta-rule-inference
description: |
  Abstract skill for inferring delta vectors based on valve comparisons
---

# Valve Delta Rule Inference

## Purpose
Provide a high-level framework for applying fixed delta vectors to tank levels based on valve-specific comparison scenarios.

## When to Use
When predicting tank levels after valve activation, requiring determination of delta vectors based on comparison cases (HIGH, EQUAL, LOW) for valves V1 (A/B), V2 (B/C), and V3 (C/D).

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Active valve (V1, V2, or V3)
- Comparison case (HIGH, EQUAL, or LOW) derived from the valve's assigned tanks

## Workflow
1. Identify the active valve and its assigned tanks
2. Determine the comparison case (HIGH, EQUAL, or LOW) based on the before-state values of the assigned tanks
3. Retrieve the delta vector for the valve and comparison case from the applicable lower-level skill
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative
5. Return the updated tank levels

## Verification
- Check that the delta vector aligns with observed transitions in lower-level skills
- Confirm that all four tanks are updated according to the valve's delta rules
- Validate that no negative tank levels are produced

## Constraints / Guardrails
- Delta vectors must be consistent with the valve's assigned tanks
- Comparison cases must be determined based on the valve's assigned tanks
- No negative tank levels allowed; clamp to zero if necessary
- Abstract skill does not resolve conflicts between lower-level skills

## Output
Updated tank levels [A, B, C, D] after applying the valve's delta vector based on the comparison case
