---
name: state-prediction-tk10-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes the following rules for valve operations based on comparison cases:  

1. **V1 (A & B):**  
   - **EQUAL (A = B):** Delta vector `[0, +1, 0, 0]` (B increases by 1).  
   - **LOW (A < B):** Delta vector `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  

2. **V2 (B & C):**  
   - **EQUAL (B = C):** Delta vector `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
   - **LOW (B < C):** Delta vector `[0, 0, 0, +1]` (D increases by 1).  

3. **V3 (C & D):**  
   - **EQUAL (C = D):** Delta vector `[+1, +1, 0, -1]` (A and B increase by 1, D decreases by 1).  

**Unverified Cases:**  
- **V2** with **HIGH (B > C)** or **V3** with **HIGH (C > D)** are untested and cannot be inferred from the trajectory.  
- **V1** with **HIGH (A > B)** is untested.  

**Evidence:**  
- Trajectory ID "H12" confirms rules for V1 (EQUAL/LOW), V2 (EQUAL/LOW), and V3 (EQUAL).  
- All deltas are applied simultaneously, with zeroing for negative values.  

**Conclusion:**  
The rules are supported by the given steps, but other comparison cases remain unresolved.
