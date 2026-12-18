---
name: state-prediction-tk06-h07
description: |
  Skill: Valve Delta Rules from Trajectory H07 with shared delta application
---

# Valve Delta Rules from Trajectory H07

## Purpose
Apply valve-specific delta rules based on comparison cases while reusing a standardized delta application operation for consistent tank level updates.

## When to Use
- When predicting tank levels after opening a valve in trajectory H07.
- After determining the comparison case (HIGH/EQUAL/LOW) for the valve's connected tanks.

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3).
- `before`: A list of four integers [A, B, C, D] representing the current tank levels.
- `comparison_case`: "HIGH", "EQUAL", or "LOW" based on the connected tanks' levels.

## Workflow
1. **Determine Comparison Case**: Compare the two tanks connected to the valve:
   - V1 (A ↔ B): Compare A and B.
   - V2 (B ↔ C): Compare B and C.
   - V3 (C ↔ D): Compare C and D.
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right.

2. **Fetch Delta Vector**: Retrieve the delta vector for the specified valve and comparison case from the skill-specific rules:
   - **Valve V1**:
     - **EQUAL (A = B):** `[0, -1, -1, 0]`
     - **HIGH (A > B):** `[1, 0, -1, 1]`
   - **Valve V2**:
     - **EQUAL (B = C):** `[1, 0, 0, 0]`
     - **HIGH (B > C):** `[0, 0, +1, -1]`
   - **Valve V3**:
     - **LOW (C < D):** `[0, +1, 0, -1]`

3. **Apply Delta Vector**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve comparison case determined | provides: standardized delta application]
   ```
   - Use the output from the reused skill to determine the updated tank levels.

## Verification
- Confirm the delta vector is applied to all four tanks.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires the `apply-delta-vector-based-on-comparison` skill to handle delta application.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector.
