---
name: state-prediction-tk03-h05
description: |
  Skill: Valve Delta Rules from Trajectory H05 with Reused Delta Application
---

### Skill: Valve Delta Rules from Trajectory H05

**Supported Rules:**  
- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[+1, 0, 0, 0]`  
    *Example:* Initial `[8,5,10,3]` → `[9,5,10,3]` (A increases by 1).  
- **V2 (B-C):**  
  - **LOW (B < C):** Delta = `[0, -1, +1, 0]`  
    *Example:* Initial `[9,5,10,3]` → `[8,4,11,3]` (B decreases by 1, C increases by 1).  
- **V3 (C-D):**  
  - **HIGH (C > D):** Delta = `[0, 0, -1, 0]`  
    *Example:* Initial `[8,4,10,3]` → `[8,4,9,3]` (C decreases by 1).  

**Unresolved Cases:**  
- **V1:** No data for `EQUAL` (A = B) or `LOW` (A < B).  
- **V2:** No data for `HIGH` (B > C) or `EQUAL`.  
- **V3:** No data for `EQUAL` (C = D) or `LOW` (C < D).  

**Observations:**  
- The trajectory confirms that the rules for V1 (HIGH), V2 (LOW), and V3 (HIGH) are consistent with the observed changes.  
- The final goal `[8,4,9,3]` is achieved by applying the specified valve actions, validating the rules for the tested cases.  
- **Untested possibilities** include other comparison cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in EQUAL/LOW), which may behave differently.  

**Applicability:**  
These rules apply only to the tested comparison cases. For other scenarios, the behavior remains unknown.

[reuse skill: valve-delta-vector-application | when: valve-comparison-case | provides: delta-vector-apply]

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Retrieve Delta Vector**:  
   - Use the shared `valve-delta-vector-application` skill to fetch the delta vector based on the valve and comparison case.  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

**Verification**  
- Confirm delta vector matches the valve and comparison case via the shared skill.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.
