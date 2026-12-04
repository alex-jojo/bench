---
name: state-prediction-tk12-h01
description: |
  Skill: Valve Action Rules from Trajectory H01
---

### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
1. **V2 (B-C):**  
   - When **B ≤ C** (EQUAL or LOW), **C increases by 1** (confirmed in steps 2 and 3 of H01).  
   - *Untested:* Behavior when **B > C** (HIGH).  

2. **V3 (C-D):**  
   - When **C = D** (EQUAL), **C increases by 1** (step 1 of H01).  
   - When **C > D** (HIGH), **C decreases by 1** and **B increases by 1** (step 4 of H01).  
   - *Untested:* Behavior when **C < D** (LOW).  

3. **V1 (A-B):**  
   - When **A < B** (LOW), **A decreases by 1** and **C increases by 1** (step 5 of H01).  
   - *Untested:* Behavior when **A ≥ B** (EQUAL or HIGH).  

**Evidence:**  
- Trajectory H01 confirms these rules for the tested cases.  
- No evidence rules out alternative explanations for untested scenarios.  

**Unresolved Cases:**  
- V2’s effect when **B > C**.  
- V3’s effect when **C < D**.  
- V1’s effect when **A ≥ B**.  

**Note:** A single trajectory cannot establish universal rules; these are provisional observations.
