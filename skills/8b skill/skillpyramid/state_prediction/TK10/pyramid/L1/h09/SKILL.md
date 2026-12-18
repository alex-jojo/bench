---
name: state-prediction-tk10-h09
description: |
  Skill: Valve Rule Inference Based on Comparison Cases with Delta Vector Reuse
---

### Skill: Valve Rule Inference Based on Comparison Cases with Delta Vector Reuse

**Supported Rules:**
- **V3 (C & D):**
  - **LOW (C < D):** Use delta vector `[0, 0, 0, -1]` (D decreases by 1).
- **V2 (B & C):**
  - **HIGH (B > C):** Use delta vector `[1, -1, 0, -1]` (A increases by 1, B decreases by 1, D decreases by 1).
  - **EQUAL (B = C):** Use delta vector `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).
  - **LOW (B < C):** Use delta vector `[0, 0, 0, +1]` (D increases by 1).
- **V1 (A & B):**
  - **HIGH (A > B):** Use delta vector `[1, 0, -1, 0]` (A increases by 1, C decreases by 1).

**Observations:**
- **Trajectory H09** confirms these rules for V3, V2, and V1 in specific comparison cases.
- **Unresolved Cases:** 
  - The rule for V1 in **EQUAL (A = B)** or **LOW (A < B)** is untested. 
  - The delta for **D** in V2's HIGH case may be an anomaly, as D's change here (from 5 → 4) aligns with the rule but conflicts with the step's overall delta vector. 
  - Step 6 (V1 in HIGH) shows D increasing by 2, which violates the ±1 constraint, suggesting possible data inconsistency or unaccounted interactions.

**Applicability:** 
- Rules are valid for the observed cases. Untested scenarios (e.g., V1 in EQUAL/LOW) require further validation. 
- The skill assumes that all changes are applied simultaneously to all four tanks, even if the delta vector affects non-connected tanks (e.g., A in V2's HIGH case).

## Workflow
1. Determine the valve (V1, V2, V3) and comparison case (HIGH/EQUAL/LOW) based on tank levels.
2. Retrieve the corresponding delta vector from the rule table.
3. [reuse skill: delta-vector-application | when: valve and comparison case | provides: apply delta vector]
4. Ensure all four tanks are updated in parallel, with levels clamped to zero if negative.

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair (determined by rule table)

## Verification
- Confirm the delta vector is applied to all four tanks simultaneously.
- Verify levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.

## Output
- New state [A', B', C', D'] with updated levels after delta application.
