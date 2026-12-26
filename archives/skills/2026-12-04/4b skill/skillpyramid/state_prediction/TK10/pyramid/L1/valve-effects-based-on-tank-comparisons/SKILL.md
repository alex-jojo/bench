---
name: valve-effects-based-on-tank-comparisons
description: |
  Abstract skill modeling valve behavior based on tank comparisons, applicable to all valve types (V1-V3) across trajectories.
---

# Valve Effects Based on Tank Comparisons

## Purpose
Models how valve operations depend on comparisons between assigned tanks, with changes applied simultaneously and clamped to zero if negative.

## When to Use
When valves are opened based on tank comparisons (HIGH, EQUAL, LOW) between their assigned tanks, and changes are applied to connected tanks based on the comparison result.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Active valve (V1: A-B, V2: B-C, V3: C-D)
- Comparison result between the valve's assigned tanks (HIGH, EQUAL, LOW)

## Workflow
1. Determine comparison result between the valve's assigned tanks (e.g., V1: A vs B)
2. Apply predefined effect based on comparison:
   - HIGH: Left tank increases by 1, right tank remains unchanged
   - EQUAL: Right tank decreases by 1, left tank remains unchanged
   - LOW: Right tank increases by 1, left tank remains unchanged
3. Apply changes simultaneously to all connected tanks
4. Clamp all tank levels to zero if negative

## Verification
- Check if tank levels match expected changes after valve operation
- Confirm that changes are applied simultaneously and clamped to zero
- Validate that comparison results correctly determine valve effects

## Constraints / Guardrails
- Only the specified valve is active at any time
- Changes are applied to the two tanks connected to the valve
- Negative tank levels are clamped to zero
- Comparison results must be determined between the valve's assigned tanks

## Output
New tank levels [A', B', C', D'] after applying the valve's effect based on the comparison result.
