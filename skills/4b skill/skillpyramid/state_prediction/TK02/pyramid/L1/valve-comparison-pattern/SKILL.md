---
name: valve-comparison-pattern
description: |
  Generalized skill for determining valve effects based on tank comparisons
---

# Valve Comparison Pattern

## Purpose
A high-level framework for solving tasks where valve effects depend on comparisons between assigned tanks.

## When to Use
When a valve's effect is determined by comparing two assigned tanks (A-B, B-C, C-D) and applying specific changes based on the comparison result (HIGH, EQUAL, LOW).

## Inputs / Expected Context
- Tank levels [A, B, C, D]
- Active valve (V1, V2, or V3)
- Comparison between the valve's assigned tanks

## Workflow
1. Compare the left tank to the right tank in the valve's assigned pair.
2. Apply the valve's effect based on the comparison result:
   - HIGH (left > right): Apply specific change to left tank
   - EQUAL (left = right): Apply specific change to left tank
   - LOW (left < right): Apply specific change to left tank
3. Apply all changes simultaneously to affected tanks.
4. Clamp tank levels to ≥0 if negative.

## Verification
- Check that changes align with observed patterns in lower-level skills
- Confirm that tank levels remain non-negative
- Validate that the comparison logic is consistent across all valves

## Constraints / Guardrails
- Only one valve can be active at a time
- Comparison logic must match the valve's assigned tank pair
- Tank levels cannot drop below zero
- No assumptions about unobserved comparison cases

## Output
Valve effect determined by comparison between assigned tanks, applied to relevant tanks with simultaneous changes and clamping.
