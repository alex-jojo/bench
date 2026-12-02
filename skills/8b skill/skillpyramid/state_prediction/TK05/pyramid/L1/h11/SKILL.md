---
name: state-prediction-tk05-h11
description: |
  Defines valve-specific rules for tank level adjustments based on comparisons, delegating core logic to tank-comparison-adjustment.
---

### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     - [reuse skill: tank-comparison-adjustment | when: V1 HIGH]
   - **EQUAL (A = B):**  
     - [reuse skill: tank-comparison-adjustment | when: V1 EQUAL]
   - **LOW (A < B):**  
     - [reuse skill: tank-comparison-adjustment | when: V1 LOW]

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):**  
     - [reuse skill: tank-comparison-adjustment | when: V2 EQUAL]
   - **LOW (B < C):**  
     - [reuse skill: tank-comparison-adjustment | when: V2 LOW]

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):**  
     - [reuse skill: tank-comparison-adjustment | when: V3 EQUAL]

**Unresolved Cases:**
- **V1 (A and B):**  
  - **EQUAL (A = B)** or **LOW (A < B)**: Effects are untested.  
- **V2 (B and C):**  
  - **HIGH (B > C)**: Effects are untested.  
- **V3 (C and D):**  
  - **LOW (C < D)**: Effects are untested.  

**Applicability:**  
These rules apply only to the observed cases in trajectory H11. Other scenarios require further experimentation.  

**Note:** The trajectory's failure (reward 0) does not invalidate these rules, as the skill is derived from the observed transitions, not the final goal.
