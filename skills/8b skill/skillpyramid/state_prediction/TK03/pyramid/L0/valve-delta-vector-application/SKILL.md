---
name: valve-delta-vector-application
description: |
  Applies predefined delta vectors to tank levels based on valve and comparison case
---

### Skill: Valve Delta Vector Application

**Purpose**  
Execute tank level adjustments using fixed delta vectors for specific valve-comparison case pairs.

**When to Use**  
- When a valve (V1, V2, or V3) is opened  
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
3. **Retrieve Delta Vector**:  
   - **V1 LOW** → [0, +1, 0, -1]  
   - **V1 EQUAL/HIGH** → [0, 0, 0, 0] (untested, default no change)  
   - **V2 LOW** → [-1, -1, +1, 0]  
   - **V2 EQUAL/HIGH** → [0, 0, 0, 0] (untested, default no change)  
   - **V3 LOW** → [-1, +1, +1, 0]  
   - **V3 EQUAL/HIGH** → [0, 0, 0, 0] (untested, default no change)  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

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

[reuse skill: valve-delta-vector-application | when: valve activation | provides: delta vector application]
