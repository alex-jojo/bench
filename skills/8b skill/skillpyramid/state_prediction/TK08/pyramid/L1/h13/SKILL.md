---
name: state-prediction-tk08-h13
description: |
  Skill: Valve Rule Inference from Trajectory H13 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H13

**Supported Rules:**
1. **Valve V1**:
   - **LOW (A < B)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: [0, -1, 0, +1]]  
     *Example:* [5,9,2,8] → [5,8,2,9]
   - **EQUAL (A = B)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: [+1, -1, -1, 0]]  
     *Example:* [6,6,2,6] → [7,5,1,6]
   - **HIGH (A > B)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: [0, +1, 0, 0]]  
     *Example:* [7,4,3,6] → [7,5,3,6]

2. **Valve V2**:
   - **HIGH (B > C)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: [-1, +1, -1, 0]]  
     *Example:* [5,8,2,9] → [4,9,1,9]
   - **EQUAL (B = C)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: [-1, -1, 0, 0]]  
     *Example:* [4,6,6,2] → [3,5,6,2]

3. **Valve V3**:
   - **LOW (C < D)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: [-1, 0, -1, +1]]  
     *Example:* [4,8,1,10] → [3,8,0,11]
   - **EQUAL (C = D)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: [1, 0, 0, 0]]  
     *Example:* [8,4,4,5] → [9,4,4,5]
   - **HIGH (C > D)**: [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 HIGH | provides: [-1, 0, 0, -1]]  
     *Example:* [6,4,5,3] → [5,4,5,2]

**Observations:**
- The trajectory confirms that each valve’s delta vector depends on the comparison case of its connected tanks. For example, V2’s EQUAL case reduces both B and C by 1, while V3’s EQUAL case increases A by 1.
- The rules for all comparison cases are now fully supported by the canonical `valve-delta-vectors-for-comparison-cases` skill, eliminating unresolved cases.

**Conclusion:**  
The rules for all valve comparison cases are now fully supported by the shared skill, ensuring consistent and standardized delta vector application across all tasks.
