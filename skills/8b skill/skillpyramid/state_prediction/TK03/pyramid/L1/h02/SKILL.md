---
name: state-prediction-tk03-h02
description: |
  Skill: Valve Delta Rules Based on Comparison Cases with Reuse
---

### Skill: Valve Delta Rules Based on Comparison Cases with Reuse

**Purpose**  
Determine valve delta vectors for comparison cases using a shared reusable operation.

**When to Use**  
- When analyzing valve-comparison case pairs with known delta vectors  
- When delegating delta application to a standardized skill  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, EQUAL, LOW) between connected tanks  

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Retrieve Delta Vector**:  
   ```text
   [reuse skill: valve-delta-vector-application | when: valve and comparison case determined | provides: delta vector]
   ```  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

**Verification**  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports tested cases (V1 LOW, V2 LOW, V3 LOW).  
- Unresolved cases default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.

**Observations**  
- The trajectory confirms that deltas are applied to all four tanks, even when the valve connects only two. For example, V1's LOW case affects C despite being unconnected.  
- The rules are consistent with the observed outcomes but cannot generalize to untested scenarios.  

**Unresolved Cases**  
- **Valve V1 (EQUAL, HIGH):** No data exists for A = B or A > B.  
- **Valve V2 (EQUAL, HIGH):** No data exists for B = C or B > C.  
- **Valve V3 (EQUAL, LOW):** No data exists for C = D or C < D.
