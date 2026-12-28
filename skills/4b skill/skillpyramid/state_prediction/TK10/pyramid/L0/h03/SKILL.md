---
name: state-prediction-tk10-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H03, the rules for valve actions are as follows:  

1. **V1 (A/B):**  
   - **LOW (A < B):** Δ = [0, -1, 0, +1]  
   - **EQUAL (A = B):** Δ = [0, +1, 0, 0]  
   *Unverified: HIGH (A > B) cases not observed in this trajectory.*  

2. **V2 (B/C):**  
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
   *Unverified: HIGH (B > C) or EQUAL (B = C) cases not observed.*  

3. **V3 (C/D):**  
   - **LOW (C < D):** Δ = [0, 0, 0, -1]  
   *Unverified: HIGH (C > D) or EQUAL (C = D) cases not observed.*  

**Supported Rules:**  
- V1's LOW and EQUAL cases are confirmed by steps in H03.  
- V2's LOW case is confirmed by step 4 (V2 on [2,2,5,9]).  
- V3's LOW case is confirmed by step 2 (V3 on [2,3,5,9]).  

**Unresolved Cases:**  
- Other comparison cases (e.g., HIGH for V1/V2/V3) are not tested in this trajectory.  
- No evidence rules out alternative deltas for untested cases (e.g., HIGH for V1 might have different Δ).  

**Key Evidence:**  
- Step 1 (V1 on [2,4,5,8]): LOW → Δ [0, -1, 0, +1].  
- Step 2 (V3 on [2,3,5,9]): LOW → Δ [0, 0, 0, -1].  
- Step 4 (V2 on [2,2,5,9]): LOW → Δ [0, 0, 0, +1].  
- Step 5 (V1 on [2,3,5,8]): LOW → Δ [0, -1, 0, +1].  
- Step 7 (V1 on [2,2,5,11]): EQUAL → Δ [0, +1, 0, 0].  

**Conclusion:**  
The rules for V1, V2, and V3 are determined for specific comparison cases in this trajectory. Other cases remain untested and require further evidence.
