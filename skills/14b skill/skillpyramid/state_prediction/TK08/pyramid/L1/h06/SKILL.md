---
name: state-prediction-tk08-h06
description: |
  Skill: Valve Action Effects from Trajectory H06 (with shared comparison logic)
---

### Skill: Valve Action Effects from Trajectory H06

**Observed Rules:**
1. **V2 (B-C) when B > C (HIGH):**  
   - **A -1**, **B +1**, **C -1**, **D 0**.  
   - Confirmed in steps 2–5 of H06 (before: [11,6,5,5] → [10,7,4,5], etc.).  

2. **V3 (C-D) when C = D (EQUAL):**  
   - **A +1**, **B 0**, **C 0**, **D 0**.  
   - Observed in step 1 of H06 (before: [10,6,5,5] → [11,6,5,5]).  

**Applicability:**  
- These rules apply **only to the tested conditions** in H06.  

**Unresolved Cases:**  
- **V2 (B-C) when B < C (LOW)** or **B = C (EQUAL)**: No data from H06.  
- **V3 (C-D) when C > D (HIGH)** or **C < D (LOW)**: No data from H06.  

**Trajectory Evidence:**  
- H06 confirms the effects of **V2 (HIGH)** and **V3 (EQUAL)**.  
- Other valve-comparison scenarios remain untested in this instance.  

**Note:** A single trajectory cannot establish universal rules. Alternative explanations for untested cases are possible.

## Workflow
1. [reuse skill: valve-comparison-logic | when: V2 action | provides: comparison state]
   - For V2 (B-C), determine if LEFT (B) is HIGH, LOW, or EQUAL to RIGHT (C)
2. If comparison state is HIGH:
   - Apply changes: A -1, B +1, C -1, D 0
3. [reuse skill: valve-comparison-logic | when: V3 action | provides: comparison state]
   - For V3 (C-D), determine if LEFT (C) is HIGH, LOW, or EQUAL to RIGHT (D)
4. If comparison state is EQUAL:
   - Apply changes: A +1, B 0, C 0, D 0
