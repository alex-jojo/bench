---
name: state-prediction-tk10-h17
description: |
  Skill: Valve Action Rules from Trajectory H17
---

### Skill: Valve Action Rules from Trajectory H17

**Supported Rules:**
1. **V1 (A-B)**:  
   - **Case**: A is LOW (A < B)  
   - **Delta**: `[0, -1, 0, +1]`  
     *Observed in step 3 of H17: B decreases by 1, D increases by 1.*  

2. **V2 (B-C)**:  
   - **Case**: B is HIGH (B > C)  
   - **Delta**: `[+1, -1, 0, -1]`  
     *Observed in steps 4–5 of H17: A increases by 1, B decreases by 1, D decreases by 1.*  

3. **V3 (C-D)**:  
   - **Case**: C is LOW (C < D)  
   - **Delta**: `[0, 0, 0, -1]`  
     *Observed in steps 1–2 of H17: D decreases by 1.*  

**Unresolved Cases:**  
- No evidence for other comparison cases (EQUAL, HIGH) for V1, V2, or V3.  
- No data on how these valves behave when their assigned tanks are equal or reversed.  

**Trajectory Evidence:**  
- **H17**: Confirms the above rules for specific comparison cases.  
- **Untested Possibilities**: Rules for other comparison cases (e.g., V1 when A ≥ B) remain unknown.  

**Conclusion:**  
Apply the observed deltas for the tested cases. Avoid assuming behavior for untested scenarios.
