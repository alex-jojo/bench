---
name: state-prediction-tk03-h18
description: |
  Skill: Valve Delta Rules for Tank Level Changes with Reuse
---

### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**  
1. **Valve V1:**  
   - **Comparison EQUAL (A = B):**  
     *Unresolved.* No observed data for V1 with A = B.  
   - **Comparison HIGH (A > B):**  
     *Unresolved.* No observed data for V1 with A > B.  
   - **Comparison LOW (A < B):**  
     *Unresolved.* No observed data for V1 with A < B.  

2. **Valve V2:**  
   - **Comparison LOW (B < C):**  
     *Unresolved.* Inconsistent deltas observed (e.g., [0, 0, +1, 0] in Step 4).  
   - **Comparison EQUAL/HIGH:**  
     *Unresolved.* Inconsistent deltas observed.  

**Unresolved Cases:**  
- **Valve V2's LOW comparison:** Delta vector inconsistent across steps.  
- **Valve V3:** No data provided to infer rules.  
- **Valve V1's comparisons:** No observed examples to define Δ.  

**Observations from Trajectory H18:**  
- The final state [4,0,9,5] fails to reach the goal [2,0,10,5], likely due to overuse of V1 (budget exhausted).  
- Delta rules for V1 and V2 are partially validated but require further testing.  

**Note:** This skill applies only to the given instance and assumes the rules are fixed per valve and comparison case. Unresolved cases may require additional data or context.

[reuse skill: valve-delta-vector-application | when: valve and comparison case determined | provides: delta vector application]

### Workflow  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Apply Delta Vector**:  
   - Retrieve delta vector from `valve-delta-vector-application` based on valve and comparison case.  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

### Verification  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

### Constraints / Guardrails  
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

### Output  
New tank levels [A, B, C, D] after applying the valve's delta vector.
