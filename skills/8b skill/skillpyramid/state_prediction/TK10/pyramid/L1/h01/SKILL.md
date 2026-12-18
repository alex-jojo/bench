---
name: state-prediction-tk10-h01
description: |
  Skill: Valve Delta Rules for Tank Level Changes
---

```markdown
# Skill: Valve Delta Rules for Tank Level Changes

## Purpose
Defines valve-comparison delta vectors for tank level changes, delegating delta application to the reusable `delta-vector-application` skill.

## When to Use
- When predicting tank levels after opening a valve with specific comparison cases (HIGH/EQUAL/LOW)
- When determining delta vectors for valves V1, V2, V3 based on tank level comparisons

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair

## Workflow
1. Identify the specified valve and comparison case from the before state.
2. Determine the delta vector based on the valve-comparison pair:
   - **Valve V3**:
     - EQUAL (C == D): Δ = [1, 1, 0, -1]
     - HIGH (C > D): Δ = [0, 1, -1, 0]
     - LOW (C < D): *Unresolved* (no evidence in trajectory)
   - **Valve V2**:
     - LOW (B < C): Δ = [0, 0, 0, 1]
     - EQUAL (B == C): Δ = [0, -1, 0, 1]
     - HIGH (B > C): *Unresolved* (no evidence in trajectory)
   - **Valve V1**:
     - HIGH (A > B): Δ = [1, 0, -1, 1]
     - EQUAL (A == B): *Unresolved* (no evidence in trajectory)
     - LOW (A < B): *Unresolved* (no evidence in trajectory)
3. [reuse skill: delta-vector-application | when: applying delta vector to tanks | provides: parallel delta application with clamping]

## Verification
- Confirm delta vectors match defined rules for the valve-comparison pair.
- Verify levels are clamped to zero if negative after delta application.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Unresolved cases (V1 EQUAL/LOW, V2 HIGH, V3 LOW) require additional evidence.
- No partial updates; all deltas are applied at once via the shared skill.

## Output
- Delta vector for the valve-comparison pair
- Reuse reference to `delta-vector-application` for tank level updates
