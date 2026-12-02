---
name: state-prediction-tk03-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H03, the following rules are established:  
- **V2 (B ↔ C):** When **B < C** (LOW), **B decreases by 1** and **C increases by 1**.  
- **V3 (C ↔ D):** When **C > D** (HIGH), **C decreases by 1** and **D remains unchanged**.  
- **V1 (A ↔ B):** When **A > B** (HIGH), **A increases by 1** and **B remains unchanged**.  

**Applicability:**  
These rules align with the observed steps in H03, where V2 and V3 were opened during HIGH/LOW comparisons, and V1 was opened during HIGH comparisons.  

**Unresolved Cases:**  
- **EQUAL comparisons** (e.g., B = C, A = B, C = D) for any valve are untested and cannot be inferred from this trajectory.  
- **Other valve interactions** (e.g., V1 during EQUAL or LOW comparisons) remain unverified.  

**Evidence:**  
- Step 1 (V2): B=6 < C=10 → B-1, C+1 → [7,5,11,6].  
- Step 2 (V3): C=11 > D=6 → C-1, D=6 → [7,5,10,6].  
- Steps 3–6 (V1): A > B → A+1, B=5 → A increases to 11.  
- Step 7 (V3): C=10 > D=6 → C-1, D=6 → [11,5,9,6].  

**Note:** The trajectory confirms the rules for HIGH/LOW comparisons but leaves EQUAL cases and other valve interactions untested.
