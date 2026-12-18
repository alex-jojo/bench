---
name: state-prediction-tk01-h19
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **V2 (B vs C):**  
  - **EQUAL (B == C):** Apply `[0, 0, +1, 0]` (C increases by 1).  
  - **LOW (B < C):** Apply `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V3 (C vs D):**  
  - **HIGH (C > D):** Apply `[+1, 0, +1, 0]` (A and C increase by 1).  
- **V1 (A vs B):**  
  - **HIGH (A > B):** Apply `[+1, 0, +1, 0]` (A and C increase by 1).  

**Unresolved Cases:**  
- **V2 (B > C):** No evidence for delta vector.  
- **V3 (EQUAL or LOW):** No evidence for delta vector.  
- **V1 (EQUAL or LOW):** No evidence for delta vector.  

**Observations from Trajectory H19:**  
- The delta vectors are consistent across steps (e.g., V2’s LOW case in steps 2 and 4).  
- The reward of 0 (budget exhaustion) does not affect the inferred rules but confirms the steps’ validity.  

**Notes:**  
- The delta vectors for V2’s LOW and V3’s HIGH cases involve simultaneous changes to all four tanks, even though the valve only affects two.  
- The same delta vector `[+1, 0, +1, 0]` applies to both V1’s HIGH and V3’s HIGH cases, suggesting shared rules for certain comparisons.  
- Unresolved cases (e.g., V2’s HIGH) require further data to determine their delta vectors.
