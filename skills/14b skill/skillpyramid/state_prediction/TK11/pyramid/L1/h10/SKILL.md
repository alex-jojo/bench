---
name: state-prediction-tk11-h10
description: |
  Skill: Valve Action Rules from Trajectory H10 (delegates delta application to shared mechanism)
---

# Valve Action Rules from Trajectory H10

## Purpose
Define valve-specific delta vectors for water level changes based on observed comparison cases, delegating the application logic to a shared delta mechanism.

## When to Use
When executing valve actions from trajectory H10 where specific tank comparison cases (HIGH/LOW/EQUAL) are known.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vectors for valve-case combinations (from observed rules)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. [reuse skill: valve-comparison-delta-application | when: valve-case combination is known | provides: delta application with clamping]
4. Use the predefined delta vectors from observed rules:
   - **V1 (A & B):**
     - **EQUAL (A=B):** `[ -1, +1, 0, 0 ]`
     - **LOW (A < B):** `[ +1, -1, 0, +1 ]`
   - **V2 (B & C):**
     - **LOW (B < C):** `[ 0, -1, 0, +1 ]`
   - **V3 (C & D):**
     - **HIGH (C > D):** `[ 0, -1, -1, 0 ]`
5. Note: Unresolved cases (V1-HIGH, V2-EQUAL/HIGH, V3-EQUAL/LOW) require further testing but follow the shared application pattern

## Verification
- Confirm delta vectors match observed rules from H10
- Ensure the shared delta application mechanism handles clamping and simultaneity
- Verify unresolved cases are explicitly documented

## Constraints / Guardrails
- Relies on predefined delta vectors from observed rules
- Does not handle unobserved cases without additional testing
- Assumes comparison cases are already determined

## Output
Updated water levels [A', B', C', D'] after applying trajectory-specific delta vectors through the shared mechanism
