---
name: state-prediction-tk05-h02
description: |
  Applies shared delta logic from valve-delta-rule-comparison-cases to infer valve rule outcomes based on trajectory H02's observed patterns.
---

### Skill: Valve Rule Inference from Trajectory H02

**Applicability:**
- Rules are derived from trajectory H02's steps, where valves V2 and V3 were opened. V1's rules remain untested due to absence in the trajectory.
- All observed steps align with the shared delta logic from `valve-delta-rule-comparison-cases`, confirming consistency. For example:
  - Step 1 (V3, LOW): `[6,4,2,4] → [6,3,3,5]` matches the shared delta for LOW (C < D).
  - Step 6 (V3, HIGH): `[7,3,6,5] → [7,2,6,4]` matches the shared delta for HIGH (C > D).

**Unresolved Cases:**
- **Valve V1:** No steps involve V1; its rules cannot be inferred.
- **Valve V2 HIGH (B > C):** No data exists to determine the delta vector for this case.
- **Valve V3 HIGH (C > D):** Covered in Step 6, but no further tests validate its generalization.

**Key Observations:**
- The delta vector applies to **all four tanks** simultaneously, regardless of the valve's connected tanks. This is critical for accurate state updates.
- The trajectory's success (reward=1) confirms the shared rules are valid for the observed cases. However, untested scenarios (e.g., V1 or V2 HIGH) remain speculative. 

[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: standardized delta vectors]

## Purpose
Applies standardized delta vectors from `valve-delta-rule-comparison-cases` to infer valve rule outcomes based on trajectory H02's observed patterns.

## When to Use
When analyzing valve actions (V2/V3) from trajectory H02, where comparison cases (HIGH/EQUAL/LOW) between connected tanks determine state transitions.

## Inputs / Expected Context
- Current water levels in [A, B, C, D] order
- Valve action (V2 or V3)
- Comparison result (HIGH/EQUAL/LOW) between connected tanks (B-C for V2, C-D for V3)

## Workflow
1. **Determine Comparison Case**: Compare the valve's connected tanks (B vs C for V2, C vs D for V3).
2. **Retrieve Delta Vector**: Use `valve-delta-rule-comparison-cases` to get the delta vector for the valve and comparison case.
3. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Verification
- Confirm deltas match observed examples (e.g., V3 LOW reduces B by 1 and increases C/D by 1).
- Ensure levels are clamped to ≥0 after updates.

## Constraints / Guardrails
- **Unresolved Cases**: Rules for V2 HIGH and V3 HIGH are untested and may vary.
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.
- **Clamping**: Negative results are set to 0.
