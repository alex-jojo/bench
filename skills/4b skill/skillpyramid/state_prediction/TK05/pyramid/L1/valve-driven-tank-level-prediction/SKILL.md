---
name: valve-driven-tank-level-prediction
description: |
  A high-level skill for predicting four-tank water levels based on valve operations, applying fixed delta vectors derived from comparison cases.
---

# Valve-Driven Tank Level Prediction

## Purpose
Predict four-tank water levels after a single valve operation, applying fixed delta vectors based on the comparison between the valve's associated tanks.

## When to Use
When a specific valve (V1, V2, or V3) is activated, and the comparison between its two associated tanks (HIGH, EQUAL, or LOW) determines the delta vector for all four tanks.

## Inputs / Expected Context
- Current water levels in tanks [A, B, C, D].
- Active valve (V1, V2, or V3).
- Comparison between the valve's associated tanks (HIGH, EQUAL, or LOW).

## Workflow
1. Identify the active valve and its associated tanks (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison case (HIGH, EQUAL, or LOW) between the valve's two tanks.
3. Use the appropriate lower-level skill to retrieve the delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks:
   - Delta vector is determined by the valve's rules for the comparison case.
   - Updates occur simultaneously: next_state[i] = max(0, before[i] + delta[i]).
5. Output the updated tank levels after applying the delta.

## Verification
- Check that only the specified valve's tanks are modified (per problem constraints).
- Ensure tank levels remain non-negative after updates.
- Validate that delta vectors align with observed patterns in lower-level skills.

## Constraints / Guardrails
- Only one valve can be active at a time.
- Delta vectors are fixed for each valve and comparison case (as defined in lower-level skills).
- Tank levels cannot drop below zero.
- Unresolved cases (e.g., missing delta vectors) are handled by lower-level skills.

## Output
Updated water levels in tanks [A, B, C, D] after applying the valve's delta vector based on the comparison case.
