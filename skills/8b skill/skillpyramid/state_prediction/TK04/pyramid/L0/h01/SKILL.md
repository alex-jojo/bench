---
name: state-prediction-tk04-h01
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Rules for Valves V1, V2, V3:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** `[+1, 0, 0, 0]`  
     *Example: Step 4 (before [10,2,3,4] → after [11,2,2,5])*  
   - **EQUAL (A = B):** `[0, 0, 0, 0]` (untested, inferred as no change)  
   - **LOW (A < B):** `[0, 0, 0, 0]` (untested, inferred as no change)  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** `[+1, -1, +1, 0]`  
     *Example: Step 2 (before [9,3,2,3] → after [10,2,3,3])*  
   - **EQUAL (B = C):** `[0, 0, 0, 0]` (untested)  
   - **LOW (B < C):** `[0, 0, 0, +1]`  
     *Example: Step 3 (before [10,2,3,3] → after [10,2,3,4])*  

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Example: Step 1 (before [9,3,2,2] → after [9,3,2,3])*  
   - **HIGH (C > D):** `[0, 0, -1, +1]`  
     *Inferred from step 5 (before [11,2,2,5] → after [12,2,3,4])*  
   - **LOW (C < D):** `[0, 0, +1, -1]`  
     *Example: Step 5 (before [11,2,2,5] → after [12,2,3,4])*  

---

**Observations & Unresolved Cases:**

- **Consistency:** Rules for V1, V3, and V2 in HIGH/LOW cases align with observed steps.  
- **Unresolved:**  
  - **Valve V2 in LOW case (step 3):** The delta `[0, 0, 0, +1]` affects **D**, which is not connected to V2. This suggests a possible error in the problem setup or an untested rule.  
  - **Valve V2 in EQUAL case:** No data exists to confirm the delta.  
  - **Valve V1 in EQUAL/LOW cases:** No examples are provided, so these remain untested.  

**Conclusion:**  
The rules derived from the trajectory are valid for the tested cases. However, the observed delta for V2 in LOW case affecting D introduces ambiguity. Future steps should validate this rule or clarify its origin.
