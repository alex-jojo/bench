---
name: state-prediction-tk11-h13
description: |
  Skill: Valve V3 Rule Application (Trajectory H13) using reusable delta rules
---

### Skill: Valve V3 Rule Application (Trajectory H13)

[reuse skill: valve-delta-rules | when: V3 is activated | provides: delta vectors for HIGH, LOW, EQUAL]

**Supported Comparison Cases for V3:**  
- **HIGH (C > D):** Delta vector = `[0, -1, -1, 0]`  
- **LOW (C < D):** Delta vector = `[0, +1, 0, 0]`  
- **EQUAL (C == D):** Delta vector = `[0, -1, +1, -1]`  

**Unresolved Case:**  
- **Comparison Case LOW (C < D):**  
  *Status:* No evidence in trajectory H13. The rules for this case remain untested and require further observation.  

**Key Observations:**  
- The delta vector is applied to all four tanks simultaneously, even if the valve only directly affects C and D.  
- This skill delegates rule lookup to `valve-delta-rules` for consistency and reuse.  

**Example:**  
For a state `[A, B, C, D] = [5, 3, 6, 6]` (C = D), opening V3 would apply `[0, -1, +1, -1]`, resulting in `[5, 2, 7, 5]`.

**Caveats:**  
- This skill applies only to V3 and the specific comparison cases observed in H13.  
- Untested scenarios (e.g., C < D) may yield different outcomes, requiring additional data.  

**Workflow:**  
1. Identify the valve (V3) and comparison case (HIGH, LOW, EQUAL) from the current state.  
2. Retrieve the corresponding delta vector from `valve-delta-rules`.  
3. Apply the delta to all four tanks (A, B, C, D) simultaneously.  
4. Clamp any tank level below zero to zero.  

**Verification:**  
- Confirm the delta vector matches the valve and comparison case via `valve-delta-rules`.  
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.  

**Constraints:**  
- Only the specified valve (V3) is active; others remain unchanged.  
- Deltas are fixed per valve/comparison case and cannot be modified.  
- Clamping to zero is enforced for negative values.
