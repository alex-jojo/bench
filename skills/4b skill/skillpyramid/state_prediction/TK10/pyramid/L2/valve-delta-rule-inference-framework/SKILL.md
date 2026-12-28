---
name: valve-delta-rule-inference-framework
description: |
  High-level framework for applying consistent delta vectors to tank levels based on valve comparisons, abstracting common patterns across multiple lower-level skills.
---

# Valve Delta Rule Inference Framework

## Purpose
Provide a reusable, high-level abstraction for predicting tank levels after valve activation by synthesizing delta vectors from specific comparison cases across valves V1 (A/B), V2 (B/C), and V3 (C/D).

## When to Use
When requiring a generalized approach to apply fixed delta vectors to tank levels based on valve-specific comparison scenarios, without resolving conflicts between lower-level skills.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Active valve (V1, V2, or V3)
- Comparison case (HIGH, EQUAL, or LOW) derived from the valve's assigned tanks
- Lower-level skills providing delta vectors for specific valve-comparison combinations

## Workflow
1. **Identify Valve and Comparison Case**: Determine the active valve and its assigned tanks, then evaluate the comparison case (HIGH, EQUAL, LOW) based on the before-state values of the assigned tanks.
2. **Retrieve Delta Vector**: Fetch the delta vector for the valve and comparison case from the relevant lower-level skill (e.g., state-prediction-tk10-h01, h02, etc.).
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.
4. **Return Updated State**: Provide the final tank levels [A, B, C, D] after applying the delta vector.

## Verification
- Confirm that the delta vector aligns with observed transitions in lower-level skills.
- Validate that all four tanks are updated according to the valve's delta rules.
- Ensure no negative tank levels are produced through clamping.

## Constraints / Guardrails
- Delta vectors must be consistent with the valve's assigned tanks.
- Comparison cases must be determined based on the valve's assigned tanks.
- No negative tank levels allowed; clamp to zero if necessary.
- Abstract skill does not resolve conflicts between lower-level skills.

## Output
Updated tank levels [A, B, C, D] after applying the valve's delta vector based on the comparison case.
