---
name: state-prediction-tk05-h14
description: |
  Skill: Valve Behavior from Observed Trajectory H14
---

### Skill: Valve Behavior from Observed Trajectory H14

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - **When A < B (LOW):**  
     - A decreases by 1, B stays same, C increases by 1, D stays same.  
     - Observed in steps 1–3 and 5–6 (before states: [6,7,...], [5,7,...], [4,7,...], [2,6,...]).  

2. **V3 (C-D Valve):**  
   - **When C > D (HIGH):**  
     - B decreases by 1, D decreases by 1; A and C stay same.  
     - Observed in steps 4 and 7 (before states: [3,7,11,7], [1,6,13,6]).  

**Applicability:**  
- These rules apply to the specific comparison cases (LOW for V1, HIGH for V3) seen in the trajectory.  
- **Unresolved Cases:**  
  - No evidence for V1 when A = B or A > B.  
  - No evidence for V3 when C = D or C < D.  
  - Other valves (V2) are not tested in this trajectory.  

**Conclusion:**  
The observed changes align with the rules above, but untested scenarios (e.g., EQUAL comparisons, other valves) remain uncertain. Trajectory H14 confirms the described behavior for the tested conditions.  

**Cited Trajectory:** H14 (steps 1–7).
