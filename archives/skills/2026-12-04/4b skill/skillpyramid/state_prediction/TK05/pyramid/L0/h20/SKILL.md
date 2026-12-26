---
name: state-prediction-tk05-h20
description: |
  **Skill Output:**
---

**Skill Output:**

Based on trajectory H20, the following rules are supported for valve effects:

- **V3 (C, D):**  
  - **HIGH (C > D):** D decreases by 1, C unchanged.  
  - **EQUAL/LOW (C ≤ D):** D increases by 1, C unchanged.  
  *(Observed in steps 1, 2, 5, 7.)*

- **V2 (B, C):**  
  - **LOW (B < C):** B and C each increase by 1.  
  *(Observed in steps 3, 4, 5.)*

- **V1 (A, B):**  
  - **LOW (A < B):** A and B remain unchanged.  
  *(Observed in step 7.)*

**Unresolved Cases:**  
- **V1:** Behavior for **HIGH (A > B)** or **EQUAL (A = B)** is untested.  
- **V2:** Behavior for **HIGH (B > C)** or **EQUAL (B = C)** is untested.  
- **V3:** Behavior for **HIGH (C > D)** is tested, but other cases (e.g., **EQUAL/LOW**) are not fully validated.  

**Applicability:**  
- Rules for V3 and V2 are confirmed via multiple steps. V1’s rule is based on a single step.  
- All changes are applied simultaneously, with negative values clamped to zero.  

**Notes:**  
- The reward of 0 in H20 suggests the goal [5,3,12,7] was not achieved, but individual steps may still be correct.  
- No evidence rules out alternative scenarios for untested cases.
