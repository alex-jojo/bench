---
name: state-prediction-tk10-h16
description: |
  Applies valve-specific delta vectors for HIGH comparison cases using the shared delta-vector-application skill
---

# Valve Rule Application for Comparison Cases

## Purpose
Applies predefined delta vectors for HIGH comparison cases on valves V2 and V3 using the shared delta-vector-application skill. This skill focuses on rule selection while delegating delta application to a reusable component.

## When to Use
- When applying valve rules for HIGH comparison cases (B>C or C>D)
- After determining the valve and comparison case from tank levels

## Inputs / Expected Context
- Valve identifier (V2 or V3)
- Comparison case (HIGH) derived from tank levels
- Initial state [A, B, C, D] for delta calculation

## Workflow
1. Identify the valve (V2 or V3) and verify HIGH comparison case (B>C or C>D)
2. Select the appropriate delta vector:
   - **Valve V2 HIGH:** `[+1, -1, 0, -1]`
   - **Valve V3 HIGH:** `[0, +1, -1, 0]`
3. [reuse skill: delta-vector-application | when: delta vector determined | provides: apply delta to tanks]
4. Confirm the resulting state matches expected values after delta application

## Verification
- Validate delta vector selection matches valve and comparison case
- Confirm delta-vector-application is invoked with correct parameters
- Ensure resulting state aligns with expected values after delta application

## Constraints / Guardrails
- Only applies to HIGH comparison cases for V2 and V3
- Relies on delta-vector-application for parallel delta application and clamping
- No partial updates; all deltas are applied at once via the shared skill

## Output
- New state [A', B', C', D'] with updated levels after delta application via the shared skill
