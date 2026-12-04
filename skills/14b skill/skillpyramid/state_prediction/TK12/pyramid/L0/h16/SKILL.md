---
name: state-prediction-tk12-h16
description: |
  **Skill:**
---

**Skill:**  
When opening **V1**, compare **A** and **B**:  
- **HIGH** (A > B): Decrease **A** by 1, increase **C** by 1, decrease **D** by 1 (clamp to 0 if negative).  
- **EQUAL** (A = B): Decrease **A** by 1.  
- **LOW** (A < B): Decrease **A** by 1, increase **C** by 1.  

**Evidence:**  
- Trajectory **H16** confirms this behavior:  
  - Steps 1–2 (A=5,3 → 4,3 → 3,3): HIGH → A-1, C+1, D-1.  
  - Step 3 (A=3, B=3): EQUAL → A-1.  
  - Step 4 (A=2, B=3): LOW → A-1, C+1.  

**Unresolved:**  
- No evidence for other valves (V2/V3) or different comparison scenarios for V1.  
- D’s behavior in LOW cases (no change) is inferred from H16 but not tested elsewhere.
