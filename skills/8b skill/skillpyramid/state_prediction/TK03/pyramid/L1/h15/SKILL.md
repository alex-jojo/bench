---
name: state-prediction-tk03-h15
description: |
  Skill: Valve Delta Rules from Trajectory H15 with Delta Vector Reuse
---

### Skill: Valve Delta Rules from Trajectory H15

**Purpose**  
Apply valve delta rules from trajectory H15 using a shared delta vector application skill for consistent tank level updates.

**When to Use**  
- When analyzing tank level changes for trajectory H15  
- When a valve (V1, V2, or V3) is opened with a known comparison case (HIGH, EQUAL, LOW)  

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
   - [reuse skill: valve-delta-vector-application | when: valve and comparison case | provides: delta vector]  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

**Verification**  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports tested delta vectors for HIGH cases (V1, V2, V3).  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.

**Key Observations:**  
- The trajectory confirms deltas for **HIGH** cases for V1, V2, and V3.  
- **LOW** and **EQUAL** cases for all valves remain untested and could have different deltas.  
- The reward of 0 indicates the budget was exhausted, but individual steps (e.g., V1’s HIGH delta) were correct.  

**Unresolved Cases:**  
- No evidence for **EQUAL** comparisons or **LOW** cases for V1 or V3.  
- Rules for **HIGH** cases are validated but may not generalize to all scenarios.  

**Applicability:**  
Use the observed rules for **HIGH** cases (V1, V2, V3). For other cases, assume unknown and require further testing.
