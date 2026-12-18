---
name: state-prediction-tk06-h03
description: |
  Infer valve rules from trajectory observations and delegate delta vector application to a shared reusable skill.
---

# Valve Rule Inference from Trajectory Observations

## Purpose
Infer valve rules from observed trajectories and delegate delta vector application to a shared reusable skill for consistent tank level updates.

## When to Use
- When analyzing valve behavior from trajectory data (H03).
- When determining valve comparison cases and delta vectors for tank level updates.

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3).
- `before`: A list of four integers [A, B, C, D] representing the current tank levels.
- `comparison_case`: "HIGH", "EQUAL", or "LOW" based on the connected tanks' levels.

## Workflow
1. **Determine Valve and Comparison Case**: Identify the valve being opened (V1, V2, or V3) and compute its comparison case based on connected tanks (HIGH/EQUAL/LOW).
   - V1 (A ↔ B): Compare A and B.
   - V2 (B ↔ C): Compare B and C.
   - V3 (C ↔ D): Compare C and D.
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right.

2. **Fetch Delta Vector**: Retrieve the delta vector for the specified valve and comparison case from the skill-specific rules (e.g., `[+1, 0, -1, +1]` for V1 HIGH).

3. **Delegate Delta Application**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve opened | provides: delta vector application]
   ```
   - Pass the valve, before state, and comparison case to the shared skill.
   - The shared skill applies the delta vector to all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Verification
- Confirm the delta vector is applied to all four tanks.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires external rules to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector.
