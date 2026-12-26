---
name: state-prediction-tk05-h13
description: |
  Predicts tank level changes based on valve activation and tank comparisons using reusable adjustment logic.
---

# Valve Effects Based on Tank Comparisons

## Purpose
Predicts tank level changes when a valve opens by delegating comparison-based adjustments to a shared skill. This skill defines valve-specific rules for V1, V2, and V3 while reusing the core comparison adjustment logic.

## When to Use
- When predicting tank level changes after activating a valve (V1, V2, or V3).
- When the comparison between connected tanks (A-B, B-C, or C-D) determines the adjustment rules.

## Inputs / Expected Context
- Current levels of all four tanks in [A, B, C, D] order.
- The valve being activated (V1, V2, or V3).
- The comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks.

## Workflow
1. **Determine Comparison**: Compare the levels of the tanks connected by the activated valve (A-B for V1, B-C for V2, C-D for V3).
2. **Trigger Adjustment**: Use the [reuse skill: tank-comparison-adjustment | when: valve activation and tank comparison | provides: level adjustments based on comparison result and valve rules] to apply the valve-specific changes.
3. **Clamp to Zero**: Set any tank level below zero to zero after adjustments.

## Verification
- Confirm that only the activated valve's rules are applied.
- Ensure all tank changes occur simultaneously and are based on the comparison result.
- Validate that levels are clamped to zero if negative.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive during this step.
- No external factors affect the adjustment logic.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
