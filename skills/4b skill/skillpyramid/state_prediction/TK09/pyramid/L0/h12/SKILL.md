---
name: state-prediction-tk09-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes the following rules for valve effects based on tank comparisons:  
- **V1 (A-B):** When **A < B (LOW)**, **B decreases by 1**; **A remains unchanged**.  
- **V2 (B-C):** When **B > C (HIGH)**, **B increases by 1** and **C decreases by 1**.  
- **V3 (C-D):** When **C ≥ D (HIGH or EQUAL)**, **C increases by 1**; **D remains unchanged**.  

**Applicability:**  
These rules apply to the given trajectory steps (H12). For example:  
- Step 1 (V1 on [6,9,6,4]): A=6 < B=9 → B → 8.  
- Step 3 (V2 on [6,8,6,4]): B=8 > C=6 → B → 9, C → 5.  
- Step 4 (V3 on [6,9,5,5]): C=5 = D=5 → C → 6.  

**Unresolved Cases:**  
- **V1 (A > B):** No data exists to determine effects when A > B.  
- **V3 (C < D):** No observed cases; untested.  
- **V2 (B = C):** No data exists to determine effects when B = C.  

**Evidence Rules Out:**  
- **V3 (C < D):** No evidence supports changes to D in this case.  
- **V1 (A > B):** No observed behavior for this scenario.  

**Trajectory ID:** H12  
**Supported by:** Steps 1, 3, 4, 5.  
**Unverified:** Steps involving comparisons not observed (e.g., A > B, B = C, C < D).
