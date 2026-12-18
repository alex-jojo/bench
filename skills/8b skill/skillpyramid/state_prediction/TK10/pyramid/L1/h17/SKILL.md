---
name: state-prediction-tk10-h17
description: |
  Skill: Valve Delta Rules for Comparison Cases with Delta Vector Reuse
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **LOW (C < D):** Delta vector `[0, 0, 0, -1]` (only D decreases by 1).
   - *Example:* Trajectory H17, Step 1: C=7, D=10 → D becomes 9.

2. **Valve V1 (A & B):**
   - **LOW (A < B):** Delta vector `[0, -1, 0, 0]` (only B decreases by 1).
   - *Example:* Trajectory H17, Step 3: A=8, B=10 → B becomes 9.

3. **Valve V2 (B & C):**
   - **HIGH (B > C):** Delta vector `[1, -1, 0, -1]` (A increases by 1, B decreases by 1, D decreases by 1).
   - *Example:* Trajectory H17, Step 4: B=9, C=7 → A=9, B=8, D=8.

**Unresolved Cases:**
- **Valve V3:** No evidence for `EQUAL (C == D)` or `HIGH (C > D)` cases.
- **Valve V1:** No evidence for `EQUAL (A == B)` or `HIGH (A > B)` cases.
- **Valve V2:** No evidence for `EQUAL (B == C)` or `LOW (B < C)` cases.

**Applicability:**  
These rules apply only to the observed comparison cases in the trajectory. Other scenarios remain untested and require additional data.

## Workflow
1. Identify the specified valve (V1, V2, V3) and comparison case (HIGH/EQUAL/LOW) from the before state.
2. [reuse skill: delta-vector-application | when: valve and comparison case determined | provides: parallel delta application to all tanks]
3. Use the retrieved delta vector to update all four tanks simultaneously with clamping.

## Verification
- Confirm delta-vector-application is invoked with correct valve and comparison case.
- Verify all four tanks are updated with the delta vector.
- Ensure levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.
