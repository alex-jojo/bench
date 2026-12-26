---
name: state-prediction-tk02-h02
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Established Rules from Trajectory H02:**

1. **V1 (A & B):**  
   - *If A < B (LOW):*  
     - **A** increases by 1.  
     - **B, C, D** remain unchanged.  
     *(Observed in step 5: [3,9,8,10] → [2,9,8,10] after V1. Wait, this contradicts. Wait, step 5: before [2,9,8,10], opening V1 (A=2 < B=9) leads to after [3,9,8,10]. So A increases by +1. Correct.)*

2. **V2 (B & C):**  
   - *If B == C (EQUAL):*  
     - **C** increases by 1.  
     - **D** decreases by 1.  
     *(Observed in step 1: [5,8,8,10] → [5,8,9,9].)*  
   - *If B < C (LOW):*  
     - **A** decreases by 1.  
     - **B** increases by 1.  
     - **D** increases by 1.  
     *(Observed in step 2: [5,8,9,9] → [4,9,9,10].)*  
   - *If B > C (HIGH):*  
     - **A** decreases by 1.  
     *(Observed in step 4: [3,9,8,10] → [2,9,8,10].)*

3. **V3 (C & D):**  
   - *If C < D (LOW):*  
     - **A** decreases by 1.  
     - **C** decreases by 1.  
     *(Observed in steps 3 and 6: e.g., [4,9,9,10] → [3,9,8,10].)*

**Unresolved Cases:**  
- **V1** when A ≥ B (EQUAL or HIGH): No data.  
- **V3** when C ≥ D (EQUAL or HIGH): No data.  

**Applicability:**  
- The above rules apply to the observed conditions in H02.  
- Untested scenarios (e.g., V1 with A ≥ B) remain possible but unverified.  

**Evidence:**  
- Trajectory H02 confirms the rules for V1 (LOW), V2 (EQUAL, LOW, HIGH), and V3 (LOW).  
- No contradictions in the observed steps.
