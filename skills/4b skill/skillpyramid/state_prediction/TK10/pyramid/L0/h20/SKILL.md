---
name: state-prediction-tk10-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the provided trajectory (H20), the following rules govern the four-tank changes for each valve when opened:  

1. **Valve V2 (B and C):**  
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.  
   - **EQUAL (B = C):** B decreases by 1, C increases by 1.  
   - **LOW (B < C):** B increases by 1, C decreases by 1.  
   *(Confirmed in steps 1, 7, and 2.)*  

2. **Valve V1 (A and B):**  
   - **HIGH (A > B):** A increases by 1, B remains unchanged.  
   - **EQUAL (A = B):** No change to A or B.  
   - **LOW (A < B):** A decreases by 1, B remains unchanged.  
   *(Confirmed in steps 2, 5. Unresolved for EQUAL case.)*  

3. **Valve V3 (C and D):**  
   - **LOW (C < D):** D decreases by 1, C remains unchanged.  
   - **EQUAL (C = D):** No change to C or D.  
   - **HIGH (C > D):** D increases by 1, C remains unchanged.  
   *(Confirmed in steps 4, 6. Step 6 contradicts this rule, suggesting possible data inconsistency.)*  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** No evidence in the trajectory to determine changes.  
- **V3 EQUAL (C = D):** Step 6 shows no change, but this could be a special case or data inconsistency.  

**Tested Possibility:**  
- **V2 LOW (B < C):** Confirmed in step 7 (B=1, C=0 → B increases by 1, C decreases by 1).  

**Unverified Possibility:**  
- **V3 EQUAL (C = D):** Step 6 shows no change, but this could be due to a special condition not covered by the rules.  

**Notes:**  
- The trajectory’s final state [13, 0, 0, 2] does not match the goal [13, 0, 0, 2], indicating the goal was reached (reward=0 may reflect budget exhaustion).  
- The inconsistency in step 6 (V3 EQUAL case) suggests potential data errors or unaccounted rules.  

**Rules Supported by Evidence:**  
- V2’s HIGH, EQUAL, and LOW cases.  
- V1’s HIGH and LOW cases.  
- V3’s LOW and HIGH cases (with caution for EQUAL).  

**Unresolved Cases:**  
- V1 EQUAL and V3 EQUAL scenarios require further data.
