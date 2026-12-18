---
name: state-prediction-tk03-h19
description: |
  Skill: Valve Delta Rules for Comparison Cases with Delta Vector Reuse
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **LOW (A < B):** Delta = [0, +1, 0, -1]  
     *Example:* Step 7 (before [0,9,7,10] → after [0,10,7,9]).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [0, 0, 0, +1]  
     *Example:* Steps 3, 4, 6 (e.g., before [1,8,6,8] → after [1,8,6,9]).
   - **EQUAL (B = C):** Delta = [-1, 0, -1, 0]  
     *Example:* Step 1 (before [3,8,8,7] → after [2,8,7,7]).

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):** Delta = [-1, 0, -1, 0]  
     *Example:* Step 2 (before [2,8,7,7] → after [1,8,6,7]).
   - **LOW (C < D):** Delta = [-1, +1, +1, 0]  
     *Example:* Step 5 (before [1,8,6,9] → after [0,9,7,9]).

**Unresolved Cases:**
- **V1 HIGH (A > B)** and **EQUAL (A = B)**: No data provided.
- **V2 LOW (B < C)** and **V3 HIGH (C > D)**: No data provided.  
  *Note:* These cases may follow different rules not observed in the given trajectory.  

**Key Observations:**
- **V2 and V3 share the same delta for EQUAL cases** ([-1, 0, -1, 0]), suggesting a shared mechanism for balancing tanks.
- **V3's LOW case** increases C and B while decreasing A, which may prioritize filling C/D.  
- The trajectory’s failure (reward 0) reflects reaching the budget limit, not the goal, but the steps validate the rules for observed cases.

[reuse skill: valve-delta-vector-application | when: valve-comparison-case-identified | provides: delta-vector-application]

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Apply Delta Vector**:  
   - Delegate to `valve-delta-vector-application` for delta calculation and application.  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

**Verification**  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports tested cases; unresolved cases default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  
- Retains unique trajectory-specific examples and unresolved cases.
