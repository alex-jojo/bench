---
name: state-prediction-tk03-h13
description: |
  Skill: Valve Delta Rules from Trajectory H13 with Reuse
---

### Skill: Valve Delta Rules from Trajectory H13

**Supported Rules:**
- **V1 (A & B):**
  - **EQUAL (A == B):** [reuse skill: valve-delta-vector-application | when: V1 EQUAL | provides: delta vector]
  - **HIGH (A > B):** [reuse skill: valve-delta-vector-application | when: V1 HIGH | provides: delta vector]
  - **LOW (A < B):** *Unobserved in trajectory*.

- **V2 (B & C):**
  - **LOW (B < C):** [reuse skill: valve-delta-vector-application | when: V2 LOW | provides: delta vector]
  - **EQUAL (B == C):** *Unobserved in trajectory*.
  - **HIGH (B > C):** *Unobserved in trajectory*.

- **V3 (C & D):**
  - **EQUAL (C == D):** [reuse skill: valve-delta-vector-application | when: V3 EQUAL | provides: delta vector]
  - **LOW (C < D):** [reuse skill: valve-delta-vector-application | when: V3 LOW | provides: delta vector]
  - **HIGH (C > D):** *Unobserved in trajectory*.

**Observations:**
- The trajectory (H13) confirms deltas for specific comparison cases but leaves other cases unresolved. For example, V1's LOW case and V2's HIGH/EQUAL cases lack evidence.
- The final state [5,2,6,7] fails to meet the goal [2,5,8,6], indicating the budget (6 steps) was exhausted without success.

**Unresolved Cases:**
- **V1 LOW (A < B):** No observed examples to determine Δ.
- **V2 EQUAL/HIGH (B == C or B > C):** No observed examples.
- **V3 HIGH (C > D):** No observed examples.

**Applicability:**
- Rules apply only to the comparison cases observed in the trajectory. Unobserved cases require further experimentation.

### Purpose
Apply valve delta rules based on observed comparison cases while reusing standardized delta vector application logic.

### When to Use
- When predicting tank levels after valve activation in trajectory H13
- When the comparison case between connected tanks matches observed patterns

### Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks

### Workflow
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Trigger Delta Application**:  
   - V1 EQUAL → [reuse skill: valve-delta-vector-application | when: V1 EQUAL | provides: delta vector]  
   - V1 HIGH → [reuse skill: valve-delta-vector-application | when: V1 HIGH | provides: delta vector]  
   - V2 LOW → [reuse skill: valve-delta-vector-application | when: V2 LOW | provides: delta vector]  
   - V3 EQUAL → [reuse skill: valve-delta-vector-application | when: V3 EQUAL | provides: delta vector]  
   - V3 LOW → [reuse skill: valve-delta-vector-application | when: V3 LOW | provides: delta vector]  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

### Verification
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

### Constraints / Guardrails
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 LOW) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

### Output
New tank levels [A, B, C, D] after applying the valve's delta vector.
