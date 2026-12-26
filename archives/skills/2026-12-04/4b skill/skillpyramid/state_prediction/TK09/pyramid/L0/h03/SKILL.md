---
name: state-prediction-tk09-h03
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory "H03", the following rules are established:

1. **Valve V2 (B and C):**  
   - When **B > C** (HIGH), **B increases by 1** and **C decreases by 1**.  
   - This is confirmed in steps 2–4, where B increases and C decreases consistently when B > C.

2. **Valve V3 (C and D):**  
   - When **C < D** (LOW), **D increases by 1** and **C remains unchanged**.  
   - This is validated in steps 0–1 and 5 (despite an inconsistency in step 5 where tank A changes, which may be an error or unrelated to V3).

3. **Valve V1 (A and B):**  
   - **No data** is provided in the trajectory for V1, so its effect remains **untested**.  

**Unresolved Cases:**  
- The step where V3 is opened (step 5) results in an unexpected change to tank A, which contradicts the valve's assigned tanks (C and D). This may indicate a data error or an unaccounted effect of V3.  
- The effect of **V1** is not observed in the trajectory and cannot be inferred.  

**Supported Rules:**  
- V2's effect is fully determined by B > C.  
- V3's effect is determined by C < D (D increases by 1).  
- V1's behavior remains unknown due to lack of data.  

**Citations:**  
- Trajectory ID: `H03`  
- Observations: Steps 0–1 (V3), steps 2–4 (V2), and step 5 (V3 with inconsistency).
