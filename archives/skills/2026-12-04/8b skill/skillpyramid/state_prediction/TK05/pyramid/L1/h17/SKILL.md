---
name: state-prediction-tk05-h17
description: |
  Applies valve-specific adjustments using shared tank comparison logic. Delegates to tank-comparison-adjustment for core level changes.
---

# Valve Action Rules for Tank Level Changes

## Purpose
Applies valve-specific adjustments to tank levels by delegating to a shared comparison logic skill. This skill defines how each valve affects connected tanks based on their comparison result.

## When to Use
- When a valve (V1, V2, or V3) is activated and its connected tanks require level adjustments.
- When the comparison between connected tanks (HIGH, EQUAL, LOW) is determined.

## Inputs / Expected Context
- Valve identifier (V1, V2, or V3).
- Current levels of the two tanks connected by the valve.
- Comparison result (HIGH, EQUAL, LOW) between the tanks.
- Valve-specific adjustment rules (defined in the shared skill).

## Workflow
1. **Determine Valve**: Identify the valve being activated (V1, V2, or V3).
2. **Compare Tanks**: Calculate the comparison result (HIGH, EQUAL, LOW) between the connected tanks.
3. **Delegate Adjustment**: 
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve activated | provides: level changes]
   ```
   Pass the valve identifier and comparison result to the shared skill.
4. **Simultaneous Changes**: Apply all level adjustments to connected tanks at once.
5. **Clamp to Zero**: Ensure no tank level falls below zero.

## Verification
- Confirm that adjustments are applied only to the specified valve's connected tanks.
- Validate that changes occur simultaneously and are based on the comparison result.
- Ensure tanks are clamped to zero if levels go negative.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- No external factors affect the adjustment logic.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
