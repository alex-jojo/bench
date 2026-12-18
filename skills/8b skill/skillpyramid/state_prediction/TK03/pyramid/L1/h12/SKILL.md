---
name: state-prediction-tk03-h12
description: |
  Skill: Valve Delta Rules from Trajectory H12 with shared delta application
---

### Skill: Valve Delta Rules from Trajectory H12

**Purpose**  
Apply valve-specific delta vectors based on comparison cases using the shared `valve-delta-vector-application` skill for standardized execution.

**When to Use**  
- When a valve (V1, V2, or V3) is activated in trajectory H12  
- When the comparison case (HIGH, EQUAL, LOW) between its connected tanks is determined  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks  

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Trigger Delta Application**:  
   - **V1 EQUAL**: [reuse skill: valve-delta-vector-application | when: V1 EQUAL | provides: delta vector]  
   - **V1 HIGH**: [reuse skill: valve-delta-vector-application | when: V1 HIGH | provides: delta vector]  
   - **V2 LOW**: [reuse skill: valve-delta-vector-application | when: V2 LOW | provides: delta vector]  
   - **V3 HIGH**: [reuse skill: valve-delta-vector-application | when: V3 HIGH | provides: delta vector]  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously using the shared skill's delta vector.  
   - Clamp negative values to zero.  

**Verification**  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports resolved cases (V1 EQUAL/HIGH, V2 LOW, V3 HIGH) from trajectory H12.  
- Unresolved cases (e.g., V1 LOW, V2 HIGH, V3 LOW) are not implemented.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.
