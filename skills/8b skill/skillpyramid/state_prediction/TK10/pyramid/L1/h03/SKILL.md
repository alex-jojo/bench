---
name: state-prediction-tk10-h03
description: |
  Skill: Valve Rule Inference from Trajectory H03 with Delta Vector Reuse
---

# Valve Rule Inference from Trajectory H03

## Purpose
Infer valve rules from trajectory data and apply delta vectors using a shared operation for consistent tank state updates.

## When to Use
- When analyzing valve behavior in trajectory H03
- When applying delta vectors for tank state prediction

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Tank levels [A, B, C, D] before valve action
- Comparison case (HIGH, EQUAL, LOW) derived from connected tanks

## Workflow
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. [reuse skill: delta-vector-application | when: valve and comparison case determined | provides: parallel delta application to all four tanks]
4. Use the delta vector from the valve-comparison rule to update all four tanks simultaneously, clamping levels to zero if negative.

## Verification
- Confirm the delta-vector-application skill is invoked with correct valve and comparison case.
- Verify all four tanks are updated with the delta vector.
- Ensure levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined in the delta-vector-application skill.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.

## Output
- New state [A', B', C', D'] with updated levels after delta application
