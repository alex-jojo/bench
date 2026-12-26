---
name: state-prediction-tk05-h04
description: |
  Skill: Valve Action Rules from Trajectory H04
---

### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1.  
     *Observed in step 5: [7,7,9,0] → [6,7,9,0].*
   - **LOW (A < B):** A decreases by 1, C increases by 1.  
     *Observed in step 6: [6,7,9,0] → [5,7,10,0].*

2. **V2 (B-C):**
   - **HIGH (B > C):** C increases by 1.  
     *Observed in step 2: [8,8,7,2] → [8,8,8,2].*
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1.  
     *Observed in step 3: [8,8,8,2] → [7,8,9,1].*

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, D decreases by 1.  
     *Observed in steps 1,4,7,8 (e.g., [8,9,7,3] → [8,8,7,2]).*

**Unresolved Cases:**
- **V1 (HIGH, A > B):** No evidence in this trajectory.
- **V2 (LOW, B < C):** No evidence in this trajectory.
- **V3 (LOW, C < D):** No evidence in this trajectory.

**Conclusion:**  
The trajectory confirms rules for V1 (EQUAL/LOW), V2 (HIGH/EQUAL), and V3 (HIGH). Unobserved cases (e.g., V1 HIGH, V2 LOW, V3 LOW) remain untested and require further validation.
