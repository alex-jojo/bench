---
name: state-prediction-tk06-h17
description: |
  Predicts tank levels after valve operations using a shared delta application skill for consistent updates.
---

# State Prediction TK06-H17

## Purpose
Predicts tank levels after opening specific valves (V1, V2, V3) based on comparison cases between connected tanks. Uses a shared skill to apply standardized delta vectors for consistent updates.

## When to Use
- When predicting tank levels after opening V1, V2, or V3 valves.
- After determining the comparison case (HIGH/EQUAL/LOW) between connected tanks.

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3).
- `before`: A list of four integers [A, B, C, D] representing current tank levels.
- `rules`: Valve-specific delta vectors for different comparison cases.

## Workflow
1. **Determine Comparison Case**: Compare connected tanks:
   - V1 (A ↔ B): Compare A and B.
   - V2 (B ↔ C): Compare B and C.
   - V3 (C ↔ D): Compare C and D.
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right.

2. **Select Delta Vector**: Use valve-specific rules to choose the delta vector based on the comparison case.

3. **Apply Delta Vector**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve action detected | provides: delta vector application]
   ```

4. **Calculate New Levels**: The shared skill applies the delta vector to all tanks simultaneously, clamping values to zero if negative.

## Verification
- Confirm the shared skill is called with correct valve, before state, and delta vector.
- Validate that all four tanks receive the delta simultaneously.
- Ensure no tank level drops below zero.

## Constraints / Guardrails
- Relies on external rules defining delta vectors for each valve and comparison case.
- Assumes comparison cases are correctly determined based on connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing updated tank levels after applying the delta vector.
