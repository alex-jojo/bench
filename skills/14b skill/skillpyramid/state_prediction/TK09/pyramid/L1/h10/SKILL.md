---
name: state-prediction-tk09-h10
description: |
  Provisional Skill for Valve Actions in Trajectory H10
---

### Provisional Skill for Valve Actions in Trajectory H10

**Observed Rules:**
1. **V3 (C-D comparison = LOW):**  
   - When **C < D**, opening **V3** results in **A-1, B0, C0, D+1**.  
   - Confirmed by step 1 of H10: [10,5,2,4] → [9,5,2,5].

2. **V1 (A-B comparison = HIGH):**  
   - When **A > B**, opening **V1** results in **A0, B-1, C+1, D+1**.  
   - Confirmed by steps 2–4 of H10: [9,5,2,5] → [9,4,3,6] → [9,3,4,7] → [9,2,5,8].

**Applicability:**  
- These rules apply to the specific comparison states and valve actions observed in H10.  
- The changes are consistent across repeated applications of the same valve and comparison (e.g., V1 in steps 2–4).

**Unresolved Cases:**  
- **V1 (A-B = EQUAL or LOW):** No evidence in H10.  
- **V2 (B-C comparisons):** No action taken in H10.  
- **V3 (C-D = HIGH or EQUAL):** Only tested for LOW in H10.  

**Note:** A single trajectory cannot establish universal rules (e.g., "V1 always does X when A > B"). These are provisional observations from H10.

## Workflow
1. Identify the valve to open (V1, V2, or V3) and its assigned tanks.
2. [reuse skill: valve-comparison-effect-determination | when: valve action and tank comparison | provides: tank level changes based on predefined rules]
3. Clamp any negative tank levels to 0.

## Verification
- Confirm the correct valve was opened and its assigned tanks were compared.
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels.
- Ensure the specific effect rules for H10 (e.g., V1 HIGH → A0, B-1, C+1, D+1) were applied via the shared skill.
- Verify no tank level is negative after clamping.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for H10:
  - V1 (A-B = HIGH): A0, B-1, C+1, D+1
  - V3 (C-D = LOW): A-1, B0, C0, D+1
