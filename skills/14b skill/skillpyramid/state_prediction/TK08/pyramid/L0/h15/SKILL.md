---
name: state-prediction-tk08-h15
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules (from trajectory H15):**  
1. **V1 (A-B comparison):**  
   - **HIGH (A > B):** `[0, +1, 0, 0]`  
     *Example:* Step 4: A=7, B=4 → B increases by 1.  
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Example:* Step 7: A=5, B=5 (EQUAL) → Not directly tested, but inferred from step 8 (A=5, B=6).  
   - **EQUAL (A = B):** ` [+1, -1, -1, 0]`  
     *Example:* Step 8: A=5, B=5 → A increases by 1, B decreases by 1, C decreases by 1.  

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** `[-1, +1, -1, 0]`  
     *Example:* Step 6: B=6, C=2 → B increases by 1, C decreases by 1, A decreases by 1.  

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[-1, 0, -1, +1]`  
     *Example:* Steps 1–3: C=7, D=9 → C decreases by 1, D increases by 1.  

**Unresolved Cases:**  
- **V1:** No evidence for **EQUAL** case beyond step 8 (though inferred).  
- **V2:** No data for **EQUAL** or **LOW** (C ≥ B).  
- **V3:** No data for **HIGH** (C > D) or **EQUAL** (C = D).  

**Constraints:**  
- Changes apply simultaneously; negative levels are clamped to 0.  
- Trajectory H15 confirms these deltas but does not rule out alternative explanations for untested cases.  

**Applicability:**  
This skill applies to valve actions in the same instance, using observed deltas for known comparison cases. Unobserved cases remain speculative.
