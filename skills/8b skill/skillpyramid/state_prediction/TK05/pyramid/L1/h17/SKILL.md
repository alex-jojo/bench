---
name: state-prediction-tk05-h17
description: |
  Applies standardized delta rules for LOW comparison cases using shared valve delta logic
---

# Valve Delta Rules for LOW Comparison (reused from standardized rules)

## Purpose
Applies pre-defined delta vectors for LOW comparison cases using the shared valve delta rule system.

## When to Use
When a valve (V1, V2, or V3) is activated and the comparison between its connected tanks indicates a LOW state (left < right).

## Inputs / Expected Context
- Current water levels in [A, B, C, D] order
- Valve action (V1, V2, or V3)
- Comparison result (LOW) between the valve's connected tanks

## Workflow
1. [reuse skill: valve-delta-rule-comparison-cases | when: LOW comparison | provides: standardized delta vectors]
2. Apply the returned delta vector to all four tanks simultaneously using `max(0, before[i] + delta[i])`

## Verification
- Confirm deltas match the shared skill's LOW case definitions:
  - V1 (A-B): [-1, 0, +1, 0]
  - V2 (B-C): [+1, 0, +1, 0]
  - V3 (C-D): [0, -1, +1, +1]

## Constraints / Guardrails
- Only handles LOW comparison cases; other cases (EQUAL/HIGH) require separate handling
- Relies on the shared skill's delta vector definitions for consistency
- Negative results are clamped to 0

## Output
Updated water levels in [A, B, C, D] order after applying the LOW comparison delta vector
