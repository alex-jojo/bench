---
name: state-prediction-tk08-h07
description: |
  Skill: Valve Delta Rules and Applicability with Reuse
---

### Skill: Valve Delta Rules and Applicability

**Supported Rules**  
1. **V1 (A & B):**  
   - **LOW (A < B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: delta vector [0,-1,0,+1]]  
   - **EQUAL (A = B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: delta vector [+1,-1,-1,0]]  
   - **HIGH (A > B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: delta vector [0,+1,0,0]]  

2. **V2 (B & C):**  
   - **HIGH (B > C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: delta vector [-1,+1,-1,0]]  
   - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: delta vector [-1,-1,0,0]]  

3. **V3 (C & D):**  
   - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: delta vector [-1,0,-1,+1]]  
   - **EQUAL (C = D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: delta vector [1,0,0,0]]  

**Unresolved Cases**  
- **V2 in HIGH case:** Resolved via canonicalized delta vector [-1,+1,-1,0] from shared skill.  
- **V3 in LOW case:** Resolved via canonicalized delta vector [-1,0,-1,+1] from shared skill.  

**Observations**  
- Rules now delegate to `valve-delta-vectors-for-comparison-cases` for consistency and reduced redundancy.  
- Trajectory H07 steps 1-6 remain valid with updated delta retrieval.  

**Citations**  
- Trajectory H07 steps 1-6 provide evidence for the rules above.  
- Shared skill `valve-delta-vectors-for-comparison-cases` resolves inconsistencies in V2 and V3 deltas.  

**Usage**  
Apply delta vectors via the shared skill for specified valve and comparison cases. Unobserved cases are now handled by the canonicalized skill.
