---
name: state-prediction-tk02-h09
description: |
  Skill: Valve Action Rules from Observed Trajectory H09 with Delta Application Delegation
---

### Skill: Valve Action Rules from Observed Trajectory H09

**Observed Rules for Valve Actions:**

1. **V1 (A-B comparison):**
   - **EQUAL (A = B):**  
     Apply delta `[+1, 0, 0, -1]` (e.g., step 1: [4,4,5,3] → [5,4,5,2]).
   - **HIGH (A > B):**  
     Apply delta `[-1, 0, -1, +1]` (e.g., step 3: [5,4,6,2] → [4,4,5,3]).
   - **LOW (A < B):**  
     Apply delta `[+1, 0, 0, 0]` (e.g., step 7: [2,6,6,5] → [3,6,6,5]).

2. **V2 (B-C comparison):**
   - **LOW (B < C):**  
     Apply delta `[-1, +1, 0, +1]` (e.g., step 4: [4,4,5,3] → [3,5,5,4]; step 6: [3,5,6,4] → [2,6,6,5]).

3. **V3 (C-D comparison):**
   - **HIGH (C > D):**  
     Apply delta `[0, 0, +1, 0]` (e.g., step 2: [5,4,5,2] → [5,4,6,2]; step 8: [3,6,6,5] → [3,6,7,5]).

**Unresolved Cases:**  
- **V2** (B-C): No evidence for **EQUAL** or **HIGH** cases.  
- **V3** (C-D): No evidence for **EQUAL** or **LOW** cases.  
- **V1** (A-B): All three cases (HIGH, EQUAL, LOW) are confirmed by trajectory H09.

## Purpose
Apply valve-specific delta vectors to tank levels based on observed rules from trajectory H09, delegating the core delta application and clamping to a shared skill.

## When to Use
When simulating the effect of opening a single valve (V1, V2, or V3) based on the observed rules from trajectory H09.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Observed delta rules for the valve and comparison case (from trajectory H09)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Retrieve the delta vector from the observed rules for the valve and comparison case
5. [reuse skill: valve-delta-application | when: delta vector retrieved | provides: updated tank levels with clamping]

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was retrieved correctly from the observed rules
- Ensure the shared skill applied the delta vector and clamped negatives

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be retrieved from observed rules (unobserved cases are not assumed)

## Output
Updated water levels [A', B', C', D'] after applying the delta vector from observed rules and clamping negatives
