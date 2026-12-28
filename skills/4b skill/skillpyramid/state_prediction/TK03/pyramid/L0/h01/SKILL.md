---
name: state-prediction-tk03-h01
description: |
  **Rules for Valve Operations**
---

The skill derived from trajectory **H01** establishes the following rules for valve operations based on comparison cases:

### **Rules for Valve Operations**
1. **V1 (A-B comparison):**
   - **LOW (A < B):** Delta vector `[0, +1, 0, -1]`.  
     *Example:* When A=5, B=9 (LOW), B increases by 1, D decreases by 1.

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** Delta vector `[-1, 0, -1, 0]`.  
     *Example:* When B=8, C=8 (EQUAL), A and C decrease by 1.
   - **HIGH (B > C):** Delta vector `[-1, 0, -1, +1]`.  
     *Example:* When B=8, C=7 (HIGH), A and C decrease by 1, D increases by 1.

3. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Delta vector `[-1, 0, -1, 0]`.  
     *Example:* When C=7, D=7 (EQUAL), A and C decrease by 1.
   - **LOW (C < D):** Delta vector `[-1, +1, +1, 0]`.  
     *Example:* When C=6, D=8 (LOW), A decreases by 1, B and C increase by 1.

### **Unresolved Cases**
- **V2 (B < C):** No observed data.  
- **V3 (C > D):** No observed data.  
- **V1 (A = B or A > B):** No observed data.  

### **Observations**
- The trajectory confirms the rules for **V1 (LOW)**, **V2 (EQUAL, HIGH)**, and **V3 (EQUAL, LOW)**.  
- The delta vectors are applied simultaneously to all four tanks, even if the valve affects only two tanks.  
- The rules are consistent with the provided steps but require further testing for unresolved cases.  

This skill captures the observed patterns but acknowledges that untested scenarios (e.g., V2 LOW, V3 HIGH, V1 EQUAL/HIGH) may have different outcomes.
