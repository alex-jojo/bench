---
name: state-prediction-tk01-h08
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory **H08**, the following rules are supported:  

1. **V1 (A/B):**  
   - **HIGH (A > B):** Delta [1, 0] (A increases by 1, B unchanged).  
     *Example:* Step 5 (before [2,0,5,5], valve V1, after [3,0,6,5]).  

2. **V2 (B/C):**  
   - **EQUAL (B = C):** Delta [0, 1] (B unchanged, C increases by 1).  
     *Example:* Step 2 (before [2,2,2,7], valve V2, after [2,2,3,7]).  
   - **LOW (B < C):** Delta [-1, 1] (B decreases by 1, C increases by 1).  
     *Example:* Step 3 (before [2,2,3,7], valve V2, after [2,1,4,6]).  

3. **V3 (C/D):**  
   - **LOW (C < D):** Delta [-1, 1] (C decreases by 1, D increases by 1).  
     *Example:* Step 1 (before [3,2,3,6], valve V3, after [2,2,2,7]).  
   - **HIGH (C > D):** Delta [1, 0] (C increases by 1, D unchanged).  
     *Example:* Step 6 (before [3,0,6,5], valve V3, after [4,0,7,5]).  

**Unresolved Cases:**  
- **V2 (B/C) in HIGH (B > C):** No evidence in H08.  
- **V3 (C/D) in EQUAL (C = D):** No evidence in H08.  

**Notes:**  
- All deltas apply simultaneously to the two tanks of the valve.  
- Negative values are clamped to 0.  
- Trajectory H08 confirms rules for V1, V2 (EQUAL/LOW), and V3 (LOW/HIGH).  
- No rule can be generalized beyond observed cases due to limited data.
