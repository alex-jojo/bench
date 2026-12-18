---
name: state-prediction-tk10-h04
description: |
  Skill: Valve Delta Rules and Applicability
---

### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **Valve V1:**
  - **LOW (A < B):** `[0, -1, 0, +1]`  
    *Example:* Step 2 (A=4, B=6 → B decreases by 1, D increases by 1).
  - **HIGH (A > B):** `[1, 0, -1, +1]`  
    *Example:* Step 4 (A=5, B=4 → A increases by 1, C decreases by 1, D increases by 1).
- **Valve V2:**
  - **HIGH (B > C):** `[1, -1, 0, -1]`  
    *Example:* Step 3 (B=5, C=3 → A increases by 1, B decreases by 1, D decreases by 1).
- **Valve V3:**
  - **EQUAL (C = D):** `[1, 1, 0, -1]`  
    *Example:* Step 1 (C=3, D=3 → A and B increase by 1, D decreases by 1).

**Unresolved Cases:**
- **Valve V1:** No evidence for `EQUAL (A = B)`.
- **Valve V2:** No evidence for `LOW (B < C)` or `EQUAL (B = C)`.
- **Valve V3:** No evidence for `HIGH (C > D)` or `LOW (C < D)`.

**Observations:**
- The rules are derived from trajectory **H04**, where each step's delta aligns with the specified comparison cases.
- All deltas are applied simultaneously to all four tanks, even if the valve only connects two tanks (e.g., V3's delta affects A and B in Step 1, which is inconsistent with the valve's assignment but matches the observed outcome).
- [reuse skill: delta-vector-application | when: delta application required | provides: parallel delta application with clamping]

## Purpose
Defines valve-comparison delta vectors for specific scenarios while delegating the parallel delta application logic to a shared skill.

## When to Use
- When determining the delta vector for a valve based on tank comparisons
- Before applying deltas to tank levels

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH/EQUAL/LOW) derived from tank levels
- Tank levels [A, B, C, D] before delta application

## Workflow
1. Identify the valve and comparison case from the current state.
2. Retrieve the predefined delta vector for the valve-comparison pair.
3. [reuse skill: delta-vector-application | when: delta application required | provides: parallel delta application with clamping]

## Verification
- Confirm delta vector matches the valve-comparison pair.
- Ensure the shared skill handles parallel application and clamping.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- This skill only defines rules; delta application is delegated.
- No partial updates; all deltas are applied at once.

## Output
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the specified valve and comparison case
