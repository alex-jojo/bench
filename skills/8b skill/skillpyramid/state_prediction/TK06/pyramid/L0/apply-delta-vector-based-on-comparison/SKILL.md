---
name: apply-delta-vector-based-on-comparison
description: |
  Apply a standardized delta vector to all four tanks (A, B, C, D) simultaneously based on valve comparison cases (HIGH/EQUAL/LOW). This atomic operation is reused across skills to handle tank level updates consistently.
---

# Apply Delta Vector Based on Comparison

## Purpose
Apply a standardized delta vector to all four tanks (A, B, C, D) simultaneously when a valve is opened, based on the comparison of its connected tanks (HIGH/EQUAL/LOW). This operation is shared across all skills that handle valve actions.

## When to Use
- When a valve (V1, V2, or V3) is opened and its comparison case (HIGH/EQUAL/LOW) is determined.
- Before applying any specific delta rules for a valve.

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3).
- `before`: A list of four integers [A, B, C, D] representing the current tank levels.
- `delta_vector`: A list of four integers [A, B, C, D] representing the delta changes for each tank.

## Workflow
1. **Determine Comparison Case**: Compare the two tanks connected to the valve:
   - V1 (A ↔ B): Compare A and B.
   - V2 (B ↔ C): Compare B and C.
   - V3 (C ↔ D): Compare C and D.
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right.

2. **Apply Delta Vector**:
   - For each tank in [A, B, C, D], calculate the new level: `max(0, before[i] + delta_vector[i])`.
   - Apply the delta simultaneously to all tanks.

## Verification
- Confirm the delta vector is applied to all four tanks.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta vector matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires external rules to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector.
