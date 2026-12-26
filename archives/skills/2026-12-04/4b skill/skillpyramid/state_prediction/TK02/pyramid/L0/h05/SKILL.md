---
name: state-prediction-tk02-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H05 demonstrates that:  
1. **V2** reduces **B** by 4 when the comparison between **B** and **C** is **HIGH** (B > C). This is observed in the first step, where B drops from 10 to 6 while C remains unchanged.  
2. **V3** increases **C** by 1 when the comparison between **C** and **D** is **EQUAL** or **HIGH** (C ≥ D). This is confirmed in steps 2–4, where C increases by 1 each time V3 is opened, regardless of the comparison.  

**Rules Established:**  
- **V2** (B-C):  
  - **HIGH** → B decreases by 4, C unchanged.  
- **V3** (C-D):  
  - **EQUAL** or **HIGH** → C increases by 1, D unchanged.  

**Unresolved Cases:**  
- The effect of **V2** when the comparison is **LOW** (B < C) is not tested.  
- The effect of **V3** when the comparison is **LOW** (C < D) is untested.  

**Evidence:**  
- Step 1: V2 opens with B=10, C=7 (HIGH) → B=6, C=7.  
- Steps 2–4: V3 opens with C=7/D=7 (EQUAL), C=8/D=7 (HIGH), C=9/D=7 (HIGH) → C increases by 1 each time.  

**Conclusion:**  
The observed rules apply to the tested cases, but untested scenarios (e.g., V2 on LOW, V3 on LOW) remain unresolved. The trajectory confirms that V2 and V3 behave as described, but further evidence is needed to validate other comparison cases.
