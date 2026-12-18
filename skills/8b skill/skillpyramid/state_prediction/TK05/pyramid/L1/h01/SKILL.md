---
name: state-prediction-tk05-h01
description: |
  Skill: Valve Delta Rules for Comparison Cases with Reuse
---

### Skill: Valve Delta Rules for Comparison Cases

[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: standardized delta vectors]

## Purpose
Provides reusable logic to compute delta vectors for valve actions based on tank level comparisons, ensuring consistent application across all tanks.

## When to Use
When a valve (V1, V2, or V3) is activated and the comparison between its connected tanks (left vs right) determines the delta vector.

## Inputs / Expected Context
- Current water levels in [A, B, C, D] order
- Valve action (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, or LOW) between the valve's connected tanks

## Workflow
1. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (e.g., A vs B for V1).
2. **Select Delta Vector**: Use the predefined delta for the valve and comparison case via the shared skill.
3. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Verification
- Confirm deltas match observed examples (e.g., V1 LOW reduces A by 1 and increases C by 1).
- Ensure levels are clamped to ≥0 after updates.

## Constraints / Guardrails
- **Unresolved Cases**: Rules for V1 EQUAL/HIGH, V2 EQUAL/HIGH, and V3 EQUAL/HIGH are untested and may vary.
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.
- **Clamping**: Negative results are set to 0.

## Output
Updated water levels in [A, B, C, D] order after applying the valve's delta vector.
