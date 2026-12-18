---
name: state-prediction-tk10-h15
description: |
  Skill: Valve Change Rules Based on Comparison Cases with Delta Vector Reuse
---

### Skill: Valve Change Rules Based on Comparison Cases

**Supported Rules:**
- **Valve V1 (A and B):**
  - **HIGH (A > B):** `[+1, 0, -1, +1]`
  - **EQUAL (A = B):** `[0, 0, 0, 0]`
  - **LOW (A < B):** `[-1, 0, +1, -1]`
- **Valve V2 (B and C):**
  - **HIGH (B > C):** `[+1, -1, 0, -1]`
  - **EQUAL (B = C):** `[0, 0, 0, 0]`
  - **LOW (B < C):** `[-1, +1, 0, +1]`
- **Valve V3 (C and D):**
  - **HIGH (C > D):** `[0, 0, +1, -1]`
  - **EQUAL (C = D):** `[0, 0, 0, 0]`
  - **LOW (C < D):** `[0, 0, -1, +1]`

**Applicability:**
- The rules apply to all steps in the trajectory, assuming the comparison case is determined by the tanks connected to the valve.
- For example, V1's comparison is between A and B, V2 between B and C, and V3 between C and D.

**Unresolved Cases:**
- The fifth step (`before: [8,1,0,6]`, `valve: V1`, `after: [9,1,0,6]`) suggests a discrepancy. The expected change for V1 in HIGH (A=8 > B=1) would be `[+1, 0, -1, +1]`, resulting in `C=0-1=-1` (clamped to 0) and `D=6+1=7`. However, the observed `D=6` indicates a possible error in the trajectory or an untested rule (e.g., D is not affected in this case).

**Observations:**
- The first three steps with V1 in HIGH consistently follow the `[+1, 0, -1, +1]` rule.
- The fourth step with V2 in HIGH (`B=2 > C=1`) matches `[+1, -1, 0, -1]`.
- The seventh step with V2 in LOW (`B=0 < C=0`) would require `[-1, +1, 0, +1]`, but the observed change is `[0, 0, 0, +1]`, suggesting an untested case or a rule override.

**Conclusion:**
The rules are consistent for most steps, but the fifth and seventh steps indicate potential exceptions or untested scenarios. The skill supports the derived rules but acknowledges unresolved cases.

[reuse skill: delta-vector-application | when: after determining valve and comparison case | provides: applies delta vector to tanks]

## Purpose
Determines valve-comparison cases and delegates delta vector application to a reusable skill.

## When to Use
- When predicting tank levels after opening a specified valve
- After identifying the valve and comparison case (HIGH/EQUAL/LOW)

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Current tank levels [A, B, C, D]
- Predefined delta vectors for valve-comparison pairs

## Workflow
1. Identify the specified valve (V1, V2, or V3).
2. Compare the levels of tanks connected to the valve:
   - V1: Compare A and B
   - V2: Compare B and C
   - V3: Compare C and D
3. Determine the comparison case (HIGH, EQUAL, or LOW) based on the comparison.
4. Retrieve the predefined delta vector for the valve and comparison case.
5. [reuse skill: delta-vector-application | when: after determining delta vector | provides: apply delta to tanks]
6. The shared skill handles simultaneous delta application and clamping.

## Verification
- Confirm the valve and comparison case are correctly identified.
- Validate that the delta vector is applied to all tanks simultaneously.
- Ensure levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.

## Output
- New state [A', B', C', D'] with updated levels after delta application
