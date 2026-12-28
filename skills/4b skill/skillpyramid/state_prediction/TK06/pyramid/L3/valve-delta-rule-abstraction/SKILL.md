---
name: valve-delta-rule-abstraction
description: |
  High-level framework for mapping tank comparisons to delta vectors across all valves and tanks
---

# Valve Delta Rule Abstraction

## Purpose
Provide a generalized method for inferring delta vectors applied to all four tanks based on valve assignments and tank comparisons, enabling abstract composition of lower-level skills.

## When to Use
When analyzing valve operations that depend on comparative tank levels (A/B, B/C, C/D) and require consistent delta vector application across all tanks.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Active valve (V1, V2, or V3)
- Comparison between assigned tanks (LOW, EQUAL, or HIGH)

## Workflow
1. Identify valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare left and right tanks in the valve's assigned pair
3. Apply pre-defined delta vector based on comparison case:
   - LOW: Left tank < Right tank
   - EQUAL: Left tank = Right tank
   - HIGH: Left tank > Right tank
4. Apply delta vector to all four tanks simultaneously:
   new_A = max(0, A + delta_A)
   new_B = max(0, B + delta_B)
   new_C = max(0, C + delta_C)
   new_D = max(0, D + delta_D)

## Verification
- Confirm delta vectors match observed patterns in lower-level skills
- Validate simultaneous application across all tanks
- Check zero-boundary constraints for tank levels

## Constraints / Guardrails
- Delta vectors must align with valve's assigned tanks
- Comparison cases must be evaluated in the order of assigned tanks
- Zero-boundary constraints apply to all tank updates
- Abstract pattern must remain agnostic to specific delta values

## Output
A generalized framework for inferring and applying valve delta vectors based on tank comparisons, compatible with all lower-level skills.
