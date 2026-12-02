---
name: state-prediction-tk05-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory H03 establishes the following rules for valve effects based on tank comparisons:  
1. **V1 (A-B):** When A < B (LOW), **A decreases by 1**, and B remains unchanged.  
2. **V2 (B-C):** When B < C (LOW), **C increases by 1**, and B remains unchanged.  
3. **V3 (C-D):** When C < D (LOW), **C and D both increase by 1**.  

**Unverified Cases:**  
- **V1 (A > B):** No data exists to determine the effect when A > B (HIGH).  
- **V2 (B > C):** No data exists to determine the effect when B > C (HIGH).  
- **V3 (C = D):** No data exists to determine the effect when C = D (EQUAL).  

**Resolutions:**  
- The rules above are derived from the given trajectory's steps, where comparisons were LOW.  
- Other comparison cases (HIGH, EQUAL) are untested and cannot be inferred from this single example.  
- The goal was achieved within the budget, confirming the validity of the inferred rules for the observed scenarios.  

**Cited Trajectory:** H03 (steps 1–7).
