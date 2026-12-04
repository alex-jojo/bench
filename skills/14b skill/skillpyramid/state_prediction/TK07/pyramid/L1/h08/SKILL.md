---
name: state-prediction-tk07-h08
description: |
  Skill: Valve Effect Rules from Trajectory H08 (Delegates Comparison Logic)
---

### Skill: Valve Effect Rules from Trajectory H08

**Established Rules:**
1. **V3 (C-D) EQUAL → [0, +1, +1, 0]**  
   - When C = D (e.g., [3,3]), opening V3 increases B and C by 1 (observed in step 1).  
2. **V1 (A-B) LOW → [0, -1, 0, 0]**  
   - When A < B (e.g., [8,11]), opening V1 decreases B by 1 (observed in step 2).  
3. **V2 (B-C) HIGH → [0, 0, -1, 0]**  
   - When B > C (e.g., [10,4]), opening V2 decreases C by 1 (observed in steps 3–6).  

**Unresolved Cases:**  
- V1 (A-B) HIGH/EQUAL, V2 (B-C) EQUAL/LOW, V3 (C-D) HIGH/LOW are untested.  
- No evidence rules out alternative explanations for unobserved scenarios.  

**Applicability:**  
- Apply the above rules when their specific comparison conditions are met.  
- Avoid assumptions about untested valve-comparison cases.  

**Workflow:**  
1. [reuse skill: valve-comparison-state-evaluator | when: valve action is initiated | provides: comparison state (HIGH/EQUAL/LOW)]  
2. For the specified valve, evaluate the comparison state between its assigned tanks using the evaluator.  
3. Apply the corresponding tank level changes based on the observed state:  
   - If V3 is EQUAL, increase B and C by 1.  
   - If V1 is LOW, decrease B by 1.  
   - If V2 is HIGH, decrease C by 1.  
4. Clamp any negative tank levels to zero after applying changes.  

**Trajectory Evidence:**  
- H08 steps 1–7 confirm the above rules.  
- Goal achieved via iterative V2 (reducing C) and V1 (reducing B).
