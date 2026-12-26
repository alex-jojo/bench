---
name: state-prediction-tk06-h17
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H17:**  
1. **V1 (A vs B):**  
   - If **A < B** (LOW), opening V1 decreases **A by 1**.  
   - *Evidence:* Step 2: [4,9,2,2] → [3,9,2,2] (A: 4→3).  

2. **V2 (B vs C):**  
   - If **B > C** (HIGH), opening V2 increases **C by 1** and decreases **D by 1** (clamped to 0 if D=0).  
   - *Evidence:* Steps 3–5: [3,9,2,2] → [3,9,3,1] (C: 2→3, D: 2→1); [3,9,4,0] → [3,9,5,0] (D clamped at 0).  

3. **V3 (C vs D):**  
   - If **C < D** (LOW), opening V3 increases **B by 1** and decreases **D by 1**.  
   - *Evidence:* Step 1: [4,8,2,3] → [4,9,2,2] (B: 8→9, D: 3→2).  

**Unresolved Cases:**  
- Effects for **EQUAL** or **HIGH** comparisons (e.g., A=B, B=C, C=D) are untested in this trajectory.  
- No evidence for **V1** when A=B or A>B, or **V3** when C=D or C>D.  

**Constraints:**  
- Negative levels are clamped to 0 (e.g., D=0 in step 5).  
- Changes apply to all tanks simultaneously, not just the valve's assigned tanks (e.g., V3 affects B despite connecting C/D).  

**Applicability:**  
- Rules apply only to the observed comparison states in H17.  
- Untested scenarios (e.g., V2 with B=C) remain hypothetical.
