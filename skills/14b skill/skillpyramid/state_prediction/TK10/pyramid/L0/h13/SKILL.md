---
name: state-prediction-tk10-h13
description: |
  Skill: Valve Action Rules from Trajectory H13
---

### Skill: Valve Action Rules from Trajectory H13

**Observed Rules:**
1. **V1 (A-B Valve) in HIGH case (A > B):**  
   - **Delta:** `[+1, 0, -1, +1]`  
   - **Effect:** Increases A by 1, decreases C by 1, increases D by 1. B remains unchanged.  
   - **Evidence:** Steps 1, 5, 6 of H13.

2. **V2 (B-C Valve) in HIGH case (B > C):**  
   - **Delta:** `[+1, -1, 0, -1]`  
   - **Effect:** Increases A by 1, decreases B by 1, decreases D by 1. C remains unchanged.  
   - **Evidence:** Steps 2, 4 of H13.

3. **V3 (C-D Valve) in LOW case (C < D):**  
   - **Delta:** `[0, 0, 0, -1]`  
   - **Effect:** Decreases D by 1. All other tanks remain unchanged.  
   - **Evidence:** Step 3 of H13.

**Unresolved Cases:**  
- **V1 in EQUAL (A = B) or LOW (A < B):** No observations.  
- **V2 in EQUAL (B = C) or LOW (B < C):** No observations.  
- **V3 in HIGH (C > D) or EQUAL (C = D):** No observations.  

**Constraints:**  
- Changes are applied simultaneously.  
- Negative levels are clamped to 0.  

**Note:** This trajectory confirms rules for specific valve-comparison pairs but does not rule out alternative behaviors for untested cases.
