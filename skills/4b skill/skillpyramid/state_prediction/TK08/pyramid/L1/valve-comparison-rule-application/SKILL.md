---
name: valve-comparison-rule-application
description: |
  Abstract skill for applying fixed delta vectors to tanks based on valve comparison cases.
---

# Valve Comparison Rule Application

## Purpose
Applies fixed delta vectors to four tanks based on comparison between assigned tanks of a specified valve. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## When to Use
When a valve is activated and its assigned tanks' comparison (HIGH, EQUAL, LOW) determines the delta vector for all four tanks.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Comparison between assigned tanks (HIGH, EQUAL, LOW)

## Workflow
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Apply the fixed delta vector for the valve and comparison case to all four tanks.
4. Clamp tank levels to zero if negative.
5. Return updated levels [A, B, C, D].

## Verification
- Check that delta vectors match observed patterns in lower-level skills.
- Confirm that all four tanks are updated simultaneously with the same delta vector.
- Validate that tank levels do not go below zero.

## Constraints / Guardrails
- Delta vectors are fixed per valve and comparison case.
- Only the specified valve is active; others remain inactive.
- Tank levels are clamped to zero if negative.

## Output
Updated water levels [A, B, C, D] after applying the valve's delta vector based on comparison case.
