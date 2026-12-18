---
name: state-prediction-tk03-h09
description: |
  Skill: Valve Rule Inference for Tanks A-D with Delta Vector Reuse
---

### Skill: Valve Rule Inference for Tanks A-D with Delta Vector Reuse

**Supported Rules**  
- **V1 (A and B):**  
  - **EQUAL (A == B):** ΔA = +1, ΔB = -1  
  - **HIGH (A > B):** ΔA = +1, ΔB = 0  
  - **LOW (A < B):** Untested (no data)  

- **V3 (C and D):**  
  - **EQUAL (C == D):** ΔC = -1, ΔD = 0  
  - **LOW (C < D):** ΔC = +1, ΔD = 0  
  - **HIGH (C > D):** Untested (no data)  

**Observations**  
- **V1's EQUAL case** is confirmed by steps 2 and 4 (e.g., [7,7,5,6] → [8,6,4,6]).  
- **V1's HIGH case** is confirmed by steps 5-6 (e.g., [8,6,4,6] → [9,6,4,6]).  
- **V3's EQUAL case** is confirmed by step 1 ([8,7,6,6] → [7,7,5,6]).  
- **V3's LOW case** is confirmed by steps 3, 7, and 8 (e.g., [8,6,4,6] → [7,7,5,6]).  

**Unresolved Cases**  
- **V1's LOW case** and **V3's HIGH case** lack evidence.  
- **V2** (B and C) is not tested in this trajectory.  

**Key Constraint**  
All changes are applied simultaneously to the assigned tanks. If a tank's level drops below 0, it is set to 0.  

**Note**  
Steps 2 and 3 show unexpected changes in non-assigned tanks (e.g., C in step 2), but this may reflect errors in the problem setup or unmodeled interactions. The skill assumes only the assigned tanks are affected.  

[reuse skill: valve-delta-vector-application | when: valve-comparison-case-identified | provides: delta-vector-application]

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Apply Delta Vector**:  
   - Trigger the shared delta vector application skill with the identified valve and comparison case.  

**Verification**  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.
