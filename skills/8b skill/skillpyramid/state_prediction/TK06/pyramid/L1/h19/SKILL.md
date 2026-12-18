---
name: state-prediction-tk06-h19
description: |
  Skill: Valve Delta Rules with Shared Delta Application
---

# Valve Delta Rules with Shared Delta Application

## Purpose
Apply specific delta rules for valves V1, V2, and V3 based on comparison cases (HIGH/EQUAL/LOW) while reusing a shared delta vector application operation.

## When to Use
- When handling valve actions with defined delta rules for specific comparison cases.
- When the comparison case is determined and the shared delta application is available.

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
   - **Valve V1 (A & B)**:
     - **LOW (A < B)**: Apply delta `[-1, 0, 0, 0]`.
   - **Valve V2 (B & C)**:
     - **HIGH (B > C)**: Apply delta `[0, 0, +1, -1]`.
   - **Valve V3 (C & D)**:
     - **HIGH (C > D)**: Apply delta `[0, +1, -1, +1]`.
     - **EQUAL (C = D)**: Apply delta `[+1, 0, 0, 0]`.

3. **Apply Delta Vector**:
   - [reuse skill: apply-delta-vector-based-on-comparison | when: delta vector determined | provides: delta vector application]
   - Pass the valve, `before` state, and delta_vector to the shared skill for delta application.

## Verification
- Confirm the delta vector matches the expected rules for the valve and comparison case.
- Validate that the shared skill applies the delta to all four tanks simultaneously.
- Ensure no tank level drops below zero (clamped to zero).

## Constraints / Guardrails
- Requires the shared skill to define delta vectors for all tested comparison cases.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector.
