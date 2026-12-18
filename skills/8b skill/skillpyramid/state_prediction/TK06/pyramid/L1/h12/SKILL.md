---
name: state-prediction-tk06-h12
description: |
  Predict tank level changes based on valve comparison cases using a shared delta application operation.
---

[reuse skill: apply-delta-vector-based-on-comparison | when: valve action detected | provides: standardized delta application]

# Valve Delta Rules and Observations

## Purpose
Predict tank level changes based on valve comparison cases (HIGH/EQUAL/LOW) for V1, V2, or V3 by reusing a shared delta application operation. This skill focuses on analyzing valve behavior while delegating delta calculation to a standardized component.

## When to Use
- When analyzing valve action trajectories with defined delta rules.
- When resolving untested comparison cases or inconsistent deltas.

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3).
- `before`: A list of four integers [A, B, C, D] representing the current tank levels.
- `comparison_case`: "HIGH", "EQUAL", or "LOW" based on the connected tanks' levels.

## Workflow
1. **Identify Valve and Comparison Case**: Determine the valve and its comparison case (e.g., V3 LOW).
2. **Trigger Shared Operation**: Use the `apply-delta-vector-based-on-comparison` skill to apply the delta vector for the valve and comparison case.
3. **Analyze Results**: Observe how the delta vector affects tank levels and note inconsistencies or untested scenarios.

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
