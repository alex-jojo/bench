---
name: state-prediction-tk06-h14
description: |
  Infer valve rules from trajectory observations by reusing standardized delta vector application for tank level updates
---

# Valve Rule Inference from Trajectory Observations

## Purpose
Infer valve behavior patterns from observed tank level changes by reusing a standardized delta vector application mechanism for consistent tank level updates.

## When to Use
- When analyzing valve behavior from observed tank level changes
- When determining delta vectors for untested comparison cases

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3)
- `before`: A list of four integers [A, B, C, D] representing current tank levels
- `comparison_case`: "HIGH", "EQUAL", or "LOW" based on connected tanks' levels

## Workflow
1. **Determine Comparison Case**: Compare the two tanks connected to the valve:
   - V1 (A ↔ B): Compare A and B
   - V2 (B ↔ C): Compare B and C
   - V3 (C ↔ D): Compare C and D
   - Use "HIGH" if left > right, "EQUAL" if equal, "LOW" if left < right

2. **Trigger Delta Application**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: {valve} {comparison_case} | provides: Δ for {valve} comparison]
   ```
   - This skill retrieves the delta vector based on the valve and comparison case

3. **Apply Delta Vector**:
   - For each tank in [A, B, C, D], calculate the new level: `max(0, before[i] + delta[i])`
   - Apply the delta simultaneously to all tanks

## Verification
- Confirm the delta vector is applied to all four tanks
- Ensure no tank level drops below zero (clamped to zero)
- Validate that the delta matches expected rules for the valve and comparison case

## Constraints / Guardrails
- Relies on external rules defined in `apply-delta-vector-based-on-comparison` for delta vectors
- Assumes correct comparison case determination based on valve connections
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas

## Output
- A list of four integers [A, B, C, D] representing the updated tank levels after applying the delta vector
