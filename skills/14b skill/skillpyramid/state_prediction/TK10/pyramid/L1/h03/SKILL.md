---
name: state-prediction-tk10-h03
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (Delegates to Shared Adjustment Logic)
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Predict the resulting water levels of all four tanks after a specified valve opens by delegating core comparison and adjustment logic to a shared reusable skill.

## When to Use
When a valve (V1, V2, or V3) is opened in trajectory H03, and the tank levels need to be updated based on the valve's assigned pair and their relative levels.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action occurs | provides: updated tank levels based on comparison]
2. Return the updated tank levels from the reuse reference.

## Verification
- Confirm that the reuse reference correctly evaluates the valve's assigned tank pair (V1: A/B, V2: B/C, V3: C/D) and applies the predefined level changes based on the comparison state (HIGH/EQUAL/LOW).
- Ensure that all tank levels are non-negative after adjustments.

## Constraints / Guardrails
- Only the specified valve opens; others remain inactive.
- All level changes occur simultaneously.
- Negative tank levels are clamped to 0.

## Output
The updated water levels of all four tanks [A, B, C, D] after applying the valve-specific adjustments based on the comparison state.
