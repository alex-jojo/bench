---
name: state-prediction-tk02-h01
description: |
  Skill: Valve Action Rules from Trajectory H01 with Delta Application Delegation
---

### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**

1. **V1 (A-B Valve):**
   - **When A > B (HIGH):**  
     `[A-1, B+0, C-1, D+1]`  
     *Observed in step 2 (before [9,8,11,9] → after [8,8,10,10]).*
   - **When A = B (EQUAL):**  
     `[A+1, B+0, C+0, D-1]`  
     *Observed in step 4 (before [7,7,11,10] → after [8,7,11,9]).*

2. **V2 (B-C Valve):**
   - **When B < C (LOW):**  
     `[A-1, B+1, C+0, D+1]`  
     *Observed in step 1 (before [10,7,11,8] → after [9,8,11,9]).*

3. **V3 (C-D Valve):**
   - **When C = D (EQUAL):**  
     `[A-1, B-1, C+1, D+0]`  
     *Observed in step 3 (before [8,8,10,10] → after [7,7,11,10]).*
   - **When C > D (HIGH):**  
     `[A+0, B+0, C+1, D+0]`  
     *Observed in step 5 (before [8,7,11,9] → after [8,7,12,9]).*

**Unresolved Cases:**  
- V1's effect when **A < B (LOW)** is untested.  
- V2's effects when **B = C (EQUAL)** or **B > C (HIGH)** are untested.  
- V3's effect when **C < D (LOW)** is untested.  

**Evidence Source:**  
Trajectory H01 steps 1–5 (ID: H01). All observed changes align with the rules above, confirming their validity for tested cases. Unobserved cases remain plausible but require further validation.

## Purpose
Define valve-specific delta vectors for tested comparison cases and delegate application to a shared skill for consistent tank-level updates.

## When to Use
When applying predefined valve rules from Trajectory H01 to predict water levels after a single valve action, using observed delta patterns for tested cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for the valve and comparison case (from observed Trajectory H01 steps)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Retrieve the delta vector from predefined rules for this valve and comparison case
5. [reuse skill: valve-delta-application | when: applying delta vector | provides: updated tank levels]
6. Clamp any resulting negative values to zero (handled by shared skill)

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was retrieved from the predefined rules for this skill
- Ensure the shared skill correctly applies the delta and clamps negatives

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be predefined for all comparison cases (untested cases are unresolved)
- Negative tank levels are not allowed (clamped to zero by shared skill)

## Output
Updated water levels [A', B', C', D'] after applying the delta vector and clamping negatives
