---
name: state-prediction-tk01-h13
description: |
  Skill: Valve Action Rules from Trajectory H13
---

### Skill: Valve Action Rules from Trajectory H13

**Supported Rules:**
1. **V1 (A-B valve):**  
   - When **A > B** (HIGH), apply delta `[+1, 0, +1, 0]`.  
   - Observed in steps: [9,5,4,7] → [9,6,4,9] (last step of H13).  

2. **V2 (B-C valve):**  
   - When **B > C** (HIGH), apply delta `[0, +1, 0, +1]`.  
   - Observed in steps: [8,4,3,6] → [8,5,3,7] (step 2) and [8,5,3,8] → [8,6,3,9] (step 5).  

3. **V3 (C-D valve):**  
   - When **C < D** (LOW), apply delta `[-1, 0, -1, +1]`.  
   - Observed in steps: [9,4,4,5] → [8,4,3,6] (step 1) and [9,5,4,7] → [8,5,3,8] (step 4).  

**Unresolved Cases:**  
- No evidence for **EQUAL** comparisons (e.g., A = B, B = C, C = D) or **LOW** for V1/V2 or **HIGH** for V3.  
- No evidence for negative deltas (e.g., reducing A or B when HIGH).  

**Trajectory Evidence:**  
- **H13** confirms the above rules for the observed comparison cases.  
- Other scenarios (e.g., V1 when A < B, V3 when C > D) remain untested.
