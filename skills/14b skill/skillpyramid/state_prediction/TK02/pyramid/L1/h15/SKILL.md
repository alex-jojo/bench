---
name: state-prediction-tk02-h15
description: |
  Skill: Valve Action Patterns from Trajectory H15 with Delta Application Delegation
---

# Valve Action Patterns from Trajectory H15

## Purpose
Apply valve-specific delta rules observed in Trajectory H15, with delta application delegated to a shared mechanism.

## When to Use
When simulating valve actions from Trajectory H15, specifically for V1 (A-B) cases with confirmed patterns.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for V1 (A-B) comparison cases (EQUAL, HIGH)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. For V1, compare A vs B:
   - If EQUAL: [reuse skill: valve-delta-application | when: A=B | provides: apply [+1, 0, 0, -1] delta]
   - If HIGH: [reuse skill: valve-delta-application | when: A>B | provides: apply [-1, 0, -1, +1] delta]
3. For V2 (B-C) and V3 (C-D), note unresolved cases with inconsistent deltas (see below)

## Verification
- Confirm V1 delta application matches Trajectory H15 observations
- Verify unresolved cases for V2 and V3 are documented as unconfirmed
- Ensure reuse references to valve-delta-application are correctly parameterized with observed delta vectors

## Constraints / Guardrails
- Only V1 has confirmed delta rules; V2/V3 require further validation
- Delta vector determination remains local to this skill; application is delegated
- Negative tank levels are clamped to zero via shared mechanism

## Output
Updated water levels [A', B', C', D'] after applying confirmed V1 rules, with unresolved cases noted

### Supported Rules:
- **V1 (A-B):**  
  - **EQUAL (A=B):** Increases A by 1, decreases D by 1 (`[+1, 0, 0, -1]`).  
    *(Observed in step 1: [3,3,3,5] → [4,3,3,4])*  
  - **HIGH (A > B):** Decreases A by 1, decreases C by 1, increases D by 1 (`[-1, 0, -1, +1]`).  
    *(Observed in step 2: [4,3,3,4] → [3,3,2,5])*  

### Unresolved Cases:
- **V2 (B-C):**  
  - **HIGH (B > C):** Observed deltas include `[-1, 0, 0, 0]` (step 3) and `[-2, 0, -1, 0]` (step 5).  
    *(Inconsistent changes; no fixed rule confirmed.)*  
- **V3 (C-D):**  
  - **LOW (C < D):** Observed deltas include `[-2, 0, -1, 0]` (step 3) and `[0, 0, -1, 0]` (step 7).  
    *(Inconsistent changes; no fixed rule confirmed.)*  

### Citations:  
- Trajectory H15 steps 1–8 show these patterns.  
- The evidence rules out consistent rules for V2 and V3 in their respective comparison cases.  
- A single example cannot establish always/never rules for V2 and V3.
