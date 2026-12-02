---
name: state-prediction-tk05-h10
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H10 establishes the following rules for valve effects based on tank comparisons:  

1. **V3 (C/D):**  
   - **EQUAL (C == D):** D increases by 1, C remains unchanged.  
   - **LOW (C < D):** Both C and D increase by 1.  
   - **HIGH (C > D):** Unresolved (no evidence in this trajectory).  

2. **V2 (B/C):**  
   - **HIGH (B > C):** C increases by 1, B remains unchanged.  
   - **EQUAL/LOW (B == C or B < C):** Unresolved (no evidence in this trajectory).  

3. **V1 (A/B):**  
   - No observations in this trajectory; rules cannot be inferred.  

**Unresolved Cases:**  
- V3's behavior when C > D.  
- V2's behavior when B == C or B < C.  
- V1's effects (no data).  

**Supported Rules:**  
- V3's EQUAL and LOW cases are confirmed via steps 1, 3, and 4.  
- V2's HIGH case is confirmed via step 2.  

**Evidence:**  
- Step 1 (V3, EQUAL → D+1).  
- Step 2 (V2, HIGH → C+1).  
- Step 3 (V3, EQUAL → D+1).  
- Step 4 (V3, LOW → C+1, D+1).  

**Note:** The trajectory includes multiple V3 openings, which may contradict the problem's "exactly once" constraint, but the rules are derived from observed outcomes.
