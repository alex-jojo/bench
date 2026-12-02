---
name: valve-effects-comparison-based
description: |
  **Abstract Skill: Valve Effects Based on Tank Comparisons**
---

## Purpose
A high-level skill that generalizes the mechanism of determining valve effects based on comparisons between assigned tanks. It abstracts the common pattern of using tank comparisons to trigger predefined changes for each valve.

## When to Use
When determining the effect of a valve (V1, V2, or V3) on tank levels based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison between assigned tanks (HIGH, EQUAL, or LOW)

## Workflow
1. **Identify Valve and Assigned Tanks**: Determine the valve (V1: A/B, V2: B/C, V3: C/D) and its assigned tanks.
2. **Compare Assigned Tanks**: Evaluate the comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. **Apply Predefined Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., A-1, B+1 for V1 when HIGH).
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Verification
- Confirm that the valve's effect is applied based on the comparison result.
- Validate that changes are applied simultaneously and clamped to zero if necessary.

## Constraints / Guardrails
- Comparison is strictly between the valve's assigned tanks.
- Changes are applied simultaneously, with no interaction between valves.
- Tank levels are clamped to zero if negative.

## Output
A generalized mechanism for determining valve effects based on tank comparisons, applicable to all lower-level skills.
