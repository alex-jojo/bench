---
name: state-prediction-tk02-h02
description: |
  Skill: Valve Action Effects Based on Trajectory H02 with Delta Application Delegation
---

### Skill: Valve Action Effects Based on Trajectory H02 with Delta Application Delegation

**Supported Rules:**
- **V2 (B-C):**  
  - **EQUAL (B=C):** `[0, 0, +1, -1]` (Observed in H02 step 1: [5,8,8,10] → [5,8,9,9]).  
  - **LOW (B < C):** `[-1, +1, 0, +1]` (Observed in H02 step 2: [5,8,9,9] → [4,9,9,10]).  
  - **HIGH (B > C):** `[-1, 0, 0, 0]` (Observed in H02 step 4: [3,9,8,10] → [2,9,8,10]).  

- **V3 (C-D):**  
  - **LOW (C < D):** `[-1, 0, -1, 0]` (Observed in H02 steps 3 and 6: [4,9,9,10] → [3,9,8,10] and [3,9,8,10] → [2,9,7,10]).  

- **V1 (A-B):**  
  - **LOW (A < B):** `[+1, 0, 0, 0]` (Observed in H02 step 5: [2,9,8,10] → [3,9,8,10]).  

**Unresolved Cases:**  
- V1's **EQUAL (A=B)** and **HIGH (A > B)** scenarios.  
- V3's **EQUAL (C=D)** and **HIGH (C > D)** scenarios.  

## Purpose
Predict water level changes after a valve action using predefined delta vectors for specific comparison states, delegating core delta application to a shared skill.

## When to Use
When simulating valve actions in H02 trajectory scenarios where tank comparisons (A-B, B-C, C-D) determine delta application.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for the valve and comparison case (see Supported Rules)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: valve action with known delta rules | provides: updated water levels after delta application]
5. Note unresolved cases where delta rules are untested (V1 EQUAL/HIGH, V3 EQUAL/HIGH)

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was applied correctly to all four tanks
- Ensure negative levels are clamped to zero
- Cross-check results against H02 trajectory observations

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be predefined for all comparison cases
- Negative tank levels are not allowed (clamp to zero)
- Unresolved cases require explicit documentation

## Output
Updated water levels [A', B', C', D'] after applying the delta vector and clamping negatives, with unresolved cases noted
