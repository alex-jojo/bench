---
name: state-prediction-tk12-h12
description: |
  Skill: Valve Behavior Based on Tank Comparisons
---

### Skill: Valve Behavior Based on Tank Comparisons

**Observed Rules from Trajectory H12:**

1. **V2 (B-C Valve):**
   - **HIGH (B > C):**  
     - A: +1  
     - B: -1  
     - C: 0  
     - D: -1  
     *(Observed in steps 1-2 of H12)*
   - **EQUAL (B = C):**  
     - A: 0  
     - B: 0  
     - C: +1  
     - D: 0  
     *(Observed in step 3 of H12)*
   - **LOW (B < C):**  
     - A: 0  
     - B: 0  
     - C: +1  
     - D: -1  
     *(Observed in step 4 of H12)*

2. **V3 (C-D Valve):**  
   - **LOW (C < D):**  
     - A: +1  
     - B: +1  
     - C: -1  
     - D: 0  
     *(Observed in step 5 of H12)*

**Applicability:**  
- These rules apply when the specified valve is opened **once** and the comparison between its assigned tanks matches the observed case (HIGH, EQUAL, LOW).  
- **Untested Possibilities:**  
  - V1 (A-B Valve) behavior for all comparison cases (no data in H12).  
  - V3 behavior for HIGH (C > D) or EQUAL (C = D) comparisons.  
  - V2 behavior for other scenarios (e.g., if B and C change dynamically during multi-step actions).  

**Unresolved Cases:**  
- No evidence rules out alternative explanations for V1 or untested V3 cases.  
- The observed V2 and V3 changes are specific to H12’s trajectory and may vary in other contexts.  

**Citations:**  
- Trajectory H12: Steps 1–5 confirm V2 and V3 changes under HIGH, EQUAL, and LOW comparisons.  
- Reward = 0 indicates the goal was not met, but intermediate steps align with the derived rules.
