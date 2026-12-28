---
name: state-prediction-tk12-h13
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory **H13**, the following rules are supported:  

1. **Valve V1** (A/B):  
   - **EQUAL** (A = B): A decreases by 1, B remains unchanged.  
   - **LOW** (A < B): A decreases by 1, B remains unchanged.  
   - **Untested**: HIGH (A > B) case (no data in trajectory).  

2. **Valve V3** (C/D):  
   - **HIGH** (C > D): C decreases by 1, D remains unchanged.  
   - **EQUAL** (C = D): C increases by 1, D remains unchanged.  
   - **Untested**: LOW (C < D) case (no data in trajectory).  

3. **Valve V2** (B/C): No observed instances in the trajectory.  

**Unresolved Cases:**  
- For **V1**, the rule for **HIGH** (A > B) is untested.  
- For **V3**, the rule for **LOW** (C < D) is untested.  
- **V2** has no data, so its behavior cannot be inferred.  

**Evidence:**  
- Steps 3 and 6 confirm **V1**’s delta for **EQUAL** and **LOW**.  
- Steps 1, 2, 4, and 5 confirm **V3**’s delta for **HIGH** and **EQUAL**.  

**Note:** A single example (e.g., V1 in EQUAL or V3 in HIGH) does not establish universal rules. Untested cases may require additional data.
