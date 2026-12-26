---
name: state-prediction-tk09-h06
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (Revised)
---

### Skill: Valve Action Effects Based on Tank Comparisons (Revised)

**Observed Rules from Trajectory H06:**
- **V2 (B-C)**:  
  - **EQUAL (B=C)** → `[A-1, B0, C+1, D0]` (Step 1: [2,7,7,6] → [1,7,8,6]).  
  - **LOW (B < C)** → `[A0, B0, C0, D+1]` (Step 3: [1,7,9,6] → [1,7,9,7]).  

- **V3 (C-D)**:  
  - **HIGH (C > D)** → `[A0, B0, C+1, D0]` (Step 2: [1,7,8,6] → [1,7,9,6]).  

- **V1 (A-B)**:  
  - **LOW (A < B)** → `[A0, B-1, C-1, D0]` (Step 4: [1,7,9,7] → [1,6,8,7]).  

**Unresolved Cases:**  
- Effects of **V1 (A-B)** when `A > B` (HIGH) or `A = B` (EQUAL) are untested.  
- Effects of **V2 (B-C)** when `B > C` (HIGH) are untested.  
- Effects of **V3 (C-D)** when `C = D` (EQUAL) or `C < D` (LOW) are untested.  

**Applicability:**  
These rules apply to the observed comparisons in H06. Untested scenarios remain possible but are not ruled out by the evidence.  

**Citations:**  
- Trajectory H06: Steps 1–5 confirm the observed rules.

## Workflow
1. Identify the valve to open (V1, V2, or V3) and its assigned tanks.
2. [reuse skill: valve-comparison-effect-determination | when: valve action | provides: updated water levels]
   - Inputs: current water levels [A, B, C, D], valve action, and predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH).
3. Return the updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH) from H06:
  - **V2 (B-C)**:
    - EQUAL → `[A-1, B0, C+1, D0]`
    - LOW → `[A0, B0, C0, D+1]`
  - **V3 (C-D)**:
    - HIGH → `[A0, B0, C+1, D0]`
  - **V1 (A-B)**:
    - LOW → `[A0, B-1, C-1, D0]`

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules must be explicitly defined for each valve and comparison state

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons
