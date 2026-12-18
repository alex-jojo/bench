---
name: state-prediction-tk06-h13
description: |
  Predict tank levels after valve action using shared delta application logic
---

# Valve Change Vectors Based on Comparison Cases

## Purpose
Predict tank levels after opening a valve (V1, V2, or V3) by determining the comparison case between connected tanks and applying standardized delta vectors via a shared operation.

## When to Use
- When predicting tank levels after a single valve action (V1, V2, or V3) is opened.
- When the comparison case (HIGH/EQUAL/LOW) between connected tanks is determined.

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

2. **Apply Delta Vector**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: delta application required | provides: standardized delta vector application]
   ```

## Verification
- Confirm the delta vector is applied to all four tanks.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires the shared skill to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases as they may have undefined deltas.

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector.
