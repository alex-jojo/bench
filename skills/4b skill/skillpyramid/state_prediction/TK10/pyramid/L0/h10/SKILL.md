---
name: state-prediction-tk10-h10
description: |
  **Skill: Valve Effects Based on Tank Comparisons**
---

**Skill: Valve Effects Based on Tank Comparisons**  
From trajectory **H10**, the following rules are supported:  

1. **V3 (C/D):**  
   - **EQUAL (C = D):**  
     - A +1, B +1, C 0, D -1.  
   - **HIGH (C > D):**  
     - A 0, B +1, C -1, D 0.  

2. **V2 (B/C):**  
   - **HIGH (B > C):**  
     - A +1, B -1, C 0, D -1.  

3. **V1 (A/B):**  
   - **HIGH (B > A):**  
     - A 0, B -1, C 0, D +1.  

**Unresolved Cases:**  
- **V3 (C/D):** If D > C (LOW), no data.  
- **V2 (B/C):** If B = C or B < C (LOW), no data.  
- **V1 (A/B):** If A = B or A < B (LOW), no data.  

**Evidence:**  
- Trajectory H10 confirms the above rules for specific comparisons.  
- All changes occur simultaneously, and negative values are clamped to zero.  
- The goal [5,8,3,3] is achieved via the sequence of valve openings.  

**Notes:**  
- A single example cannot establish universal rules (e.g., V3’s effect for D > C).  
- The skill assumes fixed, deterministic effects for each comparison case.
