---
name: valve-comparison-delta-application
description: |
  Apply predefined delta vectors to water tanks with nonnegative clamping
---

# Valve Comparison Delta Application

## Purpose
Apply a valve-specific delta vector to all four tanks based on comparison case (HIGH/LOW/EQUAL), clamping results to zero if negative.

## When to Use
When a valve is opened and its connected tanks have a known comparison case (e.g., V1 for A-B, V2 for B-C, V3 for C-D).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vector for the valve-case combination (e.g., [1, -1, 0, 0])

## Workflow
[reuse skill: valve-comparison-delta-application | when: applying delta vector | provides: clamped tank updates]
1. Apply the delta vector to all four tanks simultaneously
2. Clamp any negative tank levels to zero

## Verification
- Confirm delta vector is applied to all tanks
- Ensure all tank levels are nonnegative after application
- Validate clamping behavior for negative values

## Constraints / Guardrails
- Requires a predefined delta vector for the specific valve-case
- Does not handle unobserved or conflicting cases
- Assumes comparison cases are already determined

## Output
Updated water levels [A', B', C', D'] after applying the delta vector with clamping
