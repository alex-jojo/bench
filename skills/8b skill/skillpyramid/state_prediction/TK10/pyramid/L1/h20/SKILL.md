---
name: state-prediction-tk10-h20
description: |
  Predicts tank levels after valve operations using delta-vector-application for parallel delta application
---

# Valve Delta Rules and Observations

## Purpose
Predicts tank levels after valve operations by applying predefined delta vectors to all four tanks in parallel, using the delta-vector-application skill for consistent delta application.

## When to Use
- When predicting tank levels after opening a valve (V1, V2, or V3)
- When applying valve-specific delta vectors based on tank comparisons

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Current tank levels [A, B, C, D]
- Comparison case (HIGH, EQUAL, LOW) derived from connected tanks
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair

## Workflow
1. Identify the specified valve and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. Compare the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the delta vector for the valve-comparison pair from the rule table:
   - V3 always uses `[0, 0, 0, -1]`
   - V2 uses `[0, -1, 0, +1]` (EQUAL), `[0, -1, 0, -1]` (HIGH), or unresolved (LOW)
   - V1 uses inconsistent deltas with HIGH comparison
4. [reuse skill: delta-vector-application | when: valve-comparison-case | provides: parallel-delta-application]
5. Apply the delta vector to all four tanks simultaneously with clamping:
   - next_state[i] = max(0, before[i] + delta[i])

## Verification
- Confirm delta-vector-application is triggered with correct valve and comparison case
- Verify all four tanks are updated with the delta vector
- Ensure levels are clamped to zero if negative

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair
- Applies to all four tanks regardless of valve connections
- No partial updates; all deltas are applied at once
- Tank levels cannot go below zero

## Output
- New state [A', B', C', D'] with updated levels after delta application
