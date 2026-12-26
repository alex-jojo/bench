---
name: state-prediction-tk10-h11
description: |
  Skill: Valve Action Rules from Trajectory H11
---

### Skill: Valve Action Rules from Trajectory H11

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Example:* In H11 Step 1, A=3, B=8 (LOW) → B decreases by 1, D increases by 1.

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):** `[+1, -1, 0, -1]`  
     *Example:* In H11 Step 3, B=7, C=3 (HIGH) → A increases by 1, B decreases by 1, D decreases by 1.

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[0, 0, 0, -1]`  
     *Example:* In H11 Step 2, C=3, D=4 (LOW) → D decreases by 1.  
   - **HIGH (C > D):** `[0, +1, -1, 0]`  
     *Example:* In H11 Step 4, C=3, D=2 (HIGH) → B increases by 1, C decreases by 1.

**Unresolved Cases:**  
- No observations for **EQUAL** comparisons (e.g., V1 when A=B, V2 when B=C, V3 when C=D).  
- No data for **V1 HIGH** or **V2 LOW** cases.  

**Applicability:**  
- These rules apply to the observed comparison cases in H11.  
- Untested cases (e.g., EQUAL, unobserved HIGH/LOW for other valves) remain **unconfirmed** and may vary.  

**Note:** The trajectory does not rule out alternative rules for untested cases, but the observed transitions support the above deltas.
