

# Valve Delta Rules for Tank Level Adjustments

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Determine the comparison case** from the `before` state:
   - **HIGH**: Left tank level > Right tank level
   - **EQUAL**: Left tank level = Right tank level
   - **LOW**: Left tank level < Right tank level
3. **Apply the corresponding delta vector** for the valve and comparison case (see "Supported Rules").
4. **Update all four tanks simultaneously** using `next_state[i] = max(0, before[i] + delta[i])`.

---

## Supported Rules

### **Valve V1 (A-B)**
- **LOW (A < B)**: `[+1, 0, 0, 0]`  
  *Example:* A increases by 1, others unchanged.
- **EQUAL (A = B)**: `[+1, 0, 0, -1]`  
  *Example:* A increases by 1, D decreases by 1.
- **HIGH (A > B)**: `[-1, 0, -1, +1]`  
  *Example:* A and C decrease by 1, D increases by 1.

### **Valve V2 (B-C)**
- **LOW (B < C)**: `[-1, +1, 0, +1]`  
  *Example:* B increases by 1, D increases by 1, A decreases by 1.
- **HIGH (B > C)**: `[-1, 0, 0, 0]`  
  *Example:* A decreases by 1, others unchanged.
- **EQUAL (B = C)**: `[0, 0, +1, -1]`  
  *Example:* C increases by 1, D decreases by 1.

### **Valve V3 (C-D)**
- **LOW (C < D)**: `[-1, 0, -1, 0]`  
  *Example:* A and C decrease by 1, others unchanged.
- **EQUAL (C = D)**: `[-1, -1, +1, 0]`  
  *Example:* A and B decrease by 1, C increases by 1.
- **HIGH (C > D)**: `[0, 0, +1, 0]`  
  *Example:* C increases by 1, others unchanged.

---

## Unresolved Cases
- **V1 (A < B)**: Confirmed in multiple sources.  
- **V1 (A > B)**: Observed in some sources (e.g., H01, H07, H12), but not all.  
- **V2 (B = C)**: Observed in some sources (e.g., H02, H07, H10), but not all.  
- **V2 (B < C)**: Confirmed in multiple sources.  
- **V3 (C = D)**: Observed in some sources (e.g., H01, H07, H11), but not all.  
- **V3 (C < D)**: Confirmed in multiple sources.  

---

## Observations
- **Consistent Patterns**:  
  - V1's LOW case consistently increases A by 1.  
  - V2's LOW case affects all four tanks simultaneously.  
  - V3's LOW case decreases A and C by 1.  
- **Non-Connected Tank Changes**:  
  - Deltas for non-connected tanks (e.g., D during V1 activation) are explicitly modeled.  
- **Clamping to Zero**:  
  - Negative values are clamped to 0 (e.g., step 3 in H03).  
- **Trajectory Validation**:  
  - Rules are validated by observed steps in multiple trajectories (e.g., H01-H20).  

---

## Applicability
- **Supported Rules**: Apply to comparison cases observed in the trajectory.  
- **Unresolved Cases**: May vary based on hidden rules or untested scenarios.  
- **Edge Cases**:  
  - If a comparison case is not explicitly observed, use the most consistent delta from overlapping sources.  
  - For unresolved cases, assume the delta vector is undefined unless further evidence is provided.  

---

## Example
**Before**: `[9, 8, 11, 9]`  
**Action**: V1 (A-B)  
**Comparison Case**: HIGH (A > B)  
**Delta Vector**: `[-1, 0, -1, +1]`  
**Next State**:  
- A: `max(0, 9 - 1) = 8`  
- B: `max(0, 8 + 0) = 8`  
- C: `max(0, 11 - 1) = 10`  
- D: `max(0, 9 + 1) = 10`  
**Result**: `[8, 8, 10, 10]`  

---

## Notes
- **Conflict Resolution**: If conflicting deltas exist for the same case, prioritize rules from sources with the most consistent evidence.  
- **Unresolved Cases**: Use caution when applying rules to untested scenarios.  
- **Budget Constraints**: If the agent exhausts its budget, the goal may not be achievable with the current rules.  

This skill synthesizes all observed rules and unresolved cases from the provided trajectories, ensuring consistent application while acknowledging limitations.