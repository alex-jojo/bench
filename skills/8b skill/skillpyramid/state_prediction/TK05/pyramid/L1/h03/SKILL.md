---
name: state-prediction-tk05-h03
description: |
  Applies valve-specific level adjustments using the shared tank-comparison-adjustment logic for comparison-based changes
---

# Valve Effect Patterns with Shared Comparison Logic

## Purpose
Triggers the shared tank-comparison-adjustment skill to apply valve-specific level adjustments based on tank comparisons, ensuring consistent comparison logic across all valve operations.

## When to Use
- When a valve opens and the comparison between its connected tanks is determined.
- When the specific valve's adjustment rules are defined in this skill.

## Inputs / Expected Context
- Current levels of the two tanks connected by the valve (e.g., A and B for V1).
- The valve type (V1, V2, or V3) being activated.
- The comparison result (HIGH, EQUAL, LOW) between the tanks.

## Workflow
1. **Determine Comparison**: Compare the left and right tanks (e.g., A vs B for V1) to determine HIGH, EQUAL, or LOW.
2. **[reuse skill: tank-comparison-adjustment | when: comparison result and valve rules are known | provides: level adjustments based on comparison and valve-specific logic]**
3. **Apply Changes**: Execute the adjustments from the reused skill, ensuring simultaneous changes and zero-clamping.

## Verification
- Confirm that adjustments are applied only to the specified valve's connected tanks.
- Ensure all changes occur simultaneously and are based on the comparison result.
- Validate that tanks are clamped to zero if levels go negative.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
