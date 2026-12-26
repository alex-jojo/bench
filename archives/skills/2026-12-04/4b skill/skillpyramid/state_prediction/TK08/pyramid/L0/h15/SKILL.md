---
name: state-prediction-tk08-h15
description: |
  **Skill: Valve Effects Based on Tank Comparisons**
---

**Skill: Valve Effects Based on Tank Comparisons**

- **V1 (A and B):**  
  - **HIGH (A > B):** B increases by 1, A remains unchanged.  
  - **LOW (A < B):** B decreases by 1, A remains unchanged.  
  - **EQUAL (A = B):** A increases by 1, B decreases by 1.  

- **V2 (B and C):**  
  - **HIGH (B > C):** No change to B or C (observed in step H15:6).  
  - **LOW (B < C) and EQUAL (B = C):** Effects untested; no data in the trajectory.  

- **V3 (C and D):**  
  - **LOW (C < D):** C decreases by 1, D increases by 1 (observed in steps H15:1,2,3,5).  
  - **HIGH (C > D) and EQUAL (C = D):** Effects untested; no data in the trajectory.  

**Unresolved Cases:**  
- V2’s effects for **LOW** or **EQUAL** comparisons.  
- V3’s effects for **HIGH** or **EQUAL** comparisons.  

**Evidence Rules Out:**  
- For **V2**, when **B > C**, the effect is **zero** (no change).  

**Trajectory IDs:**  
- **H15**: Provides data for V1, V2, and V3 effects.  

**Notes:**  
- All changes occur simultaneously.  
- Negative levels are clamped to zero, but no such cases appear in the trajectory.  
- Single examples cannot confirm universal rules (e.g., V2’s HIGH case).  

This skill captures derived rules and unresolved possibilities from the trajectory.
