---
name: state-prediction-tk06-h09
description: |
  Skill: Valve Rule Inference from Trajectory H09 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H09

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (B > A):** Delta = [-1, 0, 0, 0].  
     *Evidence:* Step 8 (before [6,8,6,4], after [5,8,6,4]). B remains unchanged, A decreases by 1.

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** Delta = [0, 0, +1, -1].  
     *Evidence:* Steps 1, 2, 5, 7. B remains stable, C increases by 1, D decreases by 1.

3. **Valve V3 (C and D):**
   - **LOW (C < D):** Delta = [0, +1, 0, -1].  
     *Evidence:* Steps 3, 4. B increases by 1, D decreases by 1.
   - **HIGH (C > D):** Delta = [0, +1, -1, +1].  
     *Evidence:* Step 6. B increases by 1, C decreases by 1, D increases by 1.

**Unresolved Cases:**

- **V1's EQUAL (A = B) and LOW (A > B):** No evidence.  
- **V2's EQUAL (B = C) and LOW (C > B):** No evidence.  
- **V3's EQUAL (C = D):** No evidence.  

**Observations:**
- The rules are consistent with the trajectory's steps. For example, V3's HIGH case in Step 6 (C=6, D=4) triggers a delta that balances C and D while increasing B.  
- The trajectory's final state matches the goal, confirming the rules' validity for the observed cases.  

**Note:** Untested scenarios (e.g., EQUAL cases) could have different deltas, but the evidence rules out deviations from the observed patterns.

## Workflow
1. **Determine Comparison Case**: Compare the two tanks connected to the valve:
   - V1 (A ↔ B): Compare A and B.
   - V2 (B ↔ C): Compare B and C.
   - V3 (C ↔ D): Compare C and D.
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right.

2. **Fetch Delta Vector**: Retrieve the delta vector for the specified valve and comparison case from the skill-specific rules (e.g., `[+1, 0, -1, +1]` for V1 HIGH).

3. **Apply Delta Vector**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve_opened | provides: delta_application]
   ```
   - Pass the valve, before state, and comparison case to the reusable skill.
   - The reusable skill applies the delta vector to all tanks simultaneously, clamping levels to zero if necessary.

## Verification
- Confirm the delta vector is applied to all four tanks via the reusable skill.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires external rules to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector.
