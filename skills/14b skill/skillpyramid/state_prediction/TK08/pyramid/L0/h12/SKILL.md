---
name: state-prediction-tk08-h12
description: |
  Skill: Valve Action Outcomes from Trajectory H12
---

### Skill: Valve Action Outcomes from Trajectory H12

**Observed Rules:**
1. **V1 (A-B Valve):**
   - **LOW (A < B):** Decreases B by 1, increases D by 1.  
     *(Observed in steps 2-3: [0, -1, 0, +1] delta.)*
   - **EQUAL (A = B):** Increases A by 1, decreases B and C by 1, increases D by 1.  
     *(Observed in step 5: [+1, -1, -1, +1] delta.)*

2. **V3 (C-D Valve):**
   - **HIGH (C > D):** Decreases A and D by 1.  
     *(Observed in step 1: [-1, 0, 0, -1] delta.)*
   - **EQUAL (C = D):** Increases A by 1.  
     *(Observed in step 4: [+1, 0, 0, 0] delta.)*

**Unresolved Cases:**
- **V1 in HIGH (A > B):** No evidence in this trajectory.  
- **V3 in LOW (C < D):** No evidence in this trajectory.  
- **V2 (B-C Valve):** Not used in this trajectory.  

**Conclusion:**  
The trajectory confirms specific delta patterns for V1 and V3 under observed comparison cases. Other scenarios (e.g., V1 in HIGH, V3 in LOW, V2) remain untested and require further data.  

**Cited Trajectory:** H12 (steps 1-5).
