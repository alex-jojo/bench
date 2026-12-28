---
name: state-prediction-tk12-h17
description: |
  The supported rules for the given trajectory are:
---

The supported rules for the given trajectory are:

- **V1 (A/B):**  
  - **LOW (A < B):** Delta vector `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).  
  - **HIGH (A > B):** Delta vector `[+1, 0, -1, 0]` (A increases by 1, C decreases by 1).  
  - **EQUAL (A = B):** Not observed in the trajectory.  

- **V3 (C/D):**  
  - **EQUAL (C = D):** Delta vector `[0, 0, +1, 0]` (C increases by 1).  
  - **HIGH (C > D):** Delta vector `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
  - **LOW (C < D):** Not observed in the trajectory.  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** No data to determine the delta vector.  
- **V3 LOW (C < D):** No data to determine the delta vector.  

**Trajectory Evidence (H17):**  
- Steps confirm rules for V1 (LOW, HIGH) and V3 (EQUAL, HIGH).  
- The delta vector for V3 in HIGH comparison includes an unexpected change to B, suggesting the rule applies to all tanks, not just the valve’s assigned tanks.  

**Key Observations:**  
- The delta vector for V3 in HIGH comparison (`[0, +1, -1, 0]`) affects B, which is not part of V3’s assigned tanks (C/D).  
- The delta vector for V1 in LOW comparison (`[-1, 0, +1, 0]`) affects C, which is not part of V1’s assigned tanks (A/B).  

**Unverified Assumptions:**  
- The delta vector for V1 in EQUAL comparison is likely `[0, 0, 0, 0]` (no change), but this is not confirmed by the trajectory.  
- The delta vector for V3 in LOW comparison remains unknown.  

This skill is derived from the trajectory H17, where the steps validate the rules for V1 (LOW, HIGH) and V3 (EQUAL, HIGH), but unresolved cases require further data.
