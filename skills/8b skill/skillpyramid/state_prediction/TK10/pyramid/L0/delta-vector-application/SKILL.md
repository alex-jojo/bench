---
name: delta-vector-application
description: |
  Applies a predefined delta vector to all four tanks (A, B, C, D) in parallel when a valve is opened, based on the comparison of its connected tanks. Levels are clamped to zero if negative.
---

# Delta Vector Application for Valve-Comparison Cases

## Purpose
Applies a predefined delta vector to all four tanks (A, B, C, D) in parallel when a valve is opened, based on the comparison of its connected tanks. Levels are clamped to zero if negative.

## When to Use
- After determining the valve and comparison case (HIGH/EQUAL/LOW)
- When applying the delta vector from a valve-specific rule

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair

## Workflow
1. [reuse skill: state-prediction-tk10-h01 | when: applying delta vector | provides: parallel tank updates]
2. Retrieve the delta vector for the specified valve and comparison case.
3. Apply the delta to all four tanks simultaneously:
   - next_state[i] = max(0, before[i] + delta[i])
4. Ensure all four tanks are updated in parallel, not sequentially.

## Verification
- Confirm all four tanks are updated with the delta vector.
- Verify levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.

## Output
- New state [A', B', C', D'] with updated levels after delta application
