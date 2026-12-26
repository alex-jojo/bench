---
name: valve-delta-application
description: |
  Apply a predefined delta vector to tank levels based on comparison states between connected tanks for a specified valve, clamping negative values to zero.
---

# Valve Delta Application Based on Tank Comparison States

## Purpose
Apply a valve-specific delta vector to all four tanks based on the comparison state (HIGH/EQUAL/LOW) of its connected tanks, clamping negative values to zero.

## When to Use
When a single valve is opened and its effect depends on the relative levels of its connected tanks (e.g., V1 for A-B, V2 for B-C, V3 for C-D), and the delta vector has already been determined.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta vector for the valve and comparison case

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. [reuse skill: valve-delta-application | when: delta vector determined | provides: apply delta and clamp negatives]
4. Apply the predefined delta vector to all four tanks simultaneously
5. Clamp any resulting negative values to zero

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was applied correctly to all four tanks
- Ensure negative levels are clamped to zero

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be predefined for all comparison cases
- Negative tank levels are not allowed (clamp to zero)

## Output
Updated water levels [A', B', C', D'] after applying the delta vector and clamping negatives
