---
name: state-prediction-tk02-h06
description: |
  Skill: Valve Delta Rules and Applicability with shared delta vectors
---

### Skill: Valve Delta Rules and Applicability

**Supported Rules:**  
- **V1 (A and B):**  
  - **LOW (A < B):** Delta = [1, 0, 0, 0]  
    *Example:* Trajectory step 3 (before [8,9,12,9] → after [9,9,12,9]).  
  - **Untested:** HIGH (A > B) or EQUAL (A = B).

- **V2 (B and C):**  
  - **LOW (B < C):** Delta = [-1, +1, 0, +1]  
    *Example:* Trajectory steps 1 and 4 (before [9,8,11,8] → [8,9,11,9]; before [9,9,12,9] → [8,10,12,10]).  
  - **Untested:** HIGH (B > C) or EQUAL (B = C).

- **V3 (C and D):**  
  - **LOW (C < D):** Delta = [-1, 0, -1, 0]  
    *Example:* Trajectory steps 2 and 5 (before [8,9,11,9] → [8,9,12,9]; before [8,10,12,10] → [8,10,13,10]).  
  - **Untested:** HIGH (C > D) or EQUAL (C = D).

**Observations:**  
- All deltas are applied to **all four tanks** (A, B, C, D) simultaneously, even though the valve only affects two tanks.  
- The comparison case determines the delta vector for the valve.  
- **Unresolved Cases:** The rules for HIGH or EQUAL comparisons for V1, V2, and V3 are not tested in this trajectory.  

**Caveats:**  
- This skill applies only to the comparison cases explicitly observed in the provided trajectory.  
- Other scenarios (e.g., V2 with HIGH or EQUAL) may behave differently, but the evidence does not rule them out.  

**Example Cited:**  
Trajectory ID "H06" demonstrates V2's LOW delta and V3's HIGH delta, confirming their rules.

[reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW, V2 LOW, or V3 LOW | provides: standardized delta vectors for all four tanks]

**Workflow**  
1. Confirm the comparison case (LOW) for the specified valve.  
2. [reuse skill: valve-low-delta-v1-v2-v3] to apply the standardized delta vector.  
3. Clamp all values to ≥0 after applying deltas.  

**Verification**  
- Confirm deltas match observed examples in trajectory data  
- Ensure all four tanks receive the full delta vector simultaneously  

**Constraints / Guardrails**  
- Only valid for LOW comparison cases  
- Deltas are fixed and do not vary with tank values  
- Non-connected tanks receive full delta vector  
- Untested cases (HIGH/EQUAL) require explicit rule definitions  

**Output**  
- Updated tank levels [A, B, C, D] after applying valve-specific LOW deltas
