---
name: state-prediction-tk06-h20
description: |
  Skill: Valve Delta Rules for Tank Level Changes with Delta Application Reuse
---

### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **Comparison Case HIGH (A > B):**  
     Delta vector: `[+1, 0, -1, +1]`  
     *Applies to all tanks: A increases by 1, B unchanged, C decreases by 1, D increases by 1.*
   - **Comparison Case EQUAL (A = B):**  
     Delta vector: `[0, 0, 0, 0]`  
     *No change to any tank.*
   - **Comparison Case LOW (B > A):**  
     *Untested. Hypothesized delta: `[-1, 0, +1, -1]`*  
     *Based on pattern, but no observed example.*

2. **Valve V2 (B and C):**
   - **Comparison Case HIGH (B > C):**  
     Delta vector: `[0, 0, +1, -1]`  
     *Applies to all tanks: B unchanged, C increases by 1, D decreases by 1.*
   - **Comparison Case EQUAL (B = C):**  
     Delta vector: `[0, 0, 0, 0]`  
     *No change to any tank.*
   - **Comparison Case LOW (C > B):**  
     *Untested. Hypothesized delta: `[0, 0, -1, +1]`*  
     *Based on pattern, but no observed example.*

3. **Valve V3 (C and D):**
   - **Comparison Case HIGH (C > D):**  
     *Untested. Hypothesized delta: `[0, +1, 0, -1]`*  
     *Based on pattern, but no observed example.*
   - **Comparison Case EQUAL (C = D):**  
     Delta vector: `[0, 0, 0, 0]`  
     *No change to any tank.*
   - **Comparison Case LOW (D > C):**  
     Delta vector: `[0, +1, 0, -1]`  
     *Applies to all tanks: B increases by 1, D decreases by 1.*

**Observations from Trajectory H20:**
- **V1 HIGH (A > B):**  
  Observed in steps 1, 2, 5. Consistent delta `[+1, 0, -1, +1]`.
- **V2 HIGH (B > C):**  
  Observed in steps 6, 7. Consistent delta `[0, 0, +1, -1]`.
- **V3 LOW (D > C):**  
  Observed in steps 3, 4, 8. Consistent delta `[0, +1, 0, -1]`.

**Unresolved Cases:**
- **V1 LOW (B > A), V2 LOW (C > B), V3 HIGH (C > D):**  
  No examples in the trajectory. Hypothesized rules are speculative and require further validation.  

**Applicability:**
- Rules are valid for observed cases.  
- Untested cases may behave differently; alternative explanations are possible.  

**Example Trajectory (H20):**
- **Step 3 (V3 LOW):**  
  Before: `[12, 7, 2, 11]` → C=2, D=11 → D > C → LOW.  
  After: `[12, 8, 2, 10]` → B+1, D-1. Matches delta `[0, +1, 0, -1]`.  

**Conclusion:**  
The rules are derived from observed patterns. Untested scenarios may require additional data to confirm.

## Workflow
1. **Determine Valve and Comparison Case**: Identify the valve (V1, V2, or V3) and compare its connected tanks:
   - V1 (A ↔ B): Compare A and B.
   - V2 (B ↔ C): Compare B and C.
   - V3 (C ↔ D): Compare C and D.
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right.

2. **Fetch Delta Vector**: Retrieve the delta vector for the specified valve and comparison case from the skill-specific rules.

3. **Apply Delta Vector**:  
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: delta vector determined | provides: tank level updates]
   ```

## Verification
- Confirm the delta vector is applied to all four tanks.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires external rules to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.
