---
name: state-prediction-tk10-h12
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (Delegated to Shared Logic)
---

# Valve Action Effects Based on Tank Comparisons (Delegated to Shared Logic)

## Purpose
Determine the water level changes resulting from opening a specific valve (V1, V2, or V3) by delegating to the shared tank comparison and adjustment logic.

## When to Use
When a valve is opened and its assigned tank pair (V1: A/B, V2: B/C, V3: C/D) needs to be evaluated for level changes based on their comparison state.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. Identify the valve being opened (V1, V2, or V3).
2. [reuse skill: tank-comparison-level-adjustment | when: valve action | provides: updated tank levels based on comparison state]
3. Return the updated water levels of all four tanks after applying the valve-specific adjustments.

## Verification
- Confirm that the shared skill correctly evaluates the comparison state (HIGH/EQUAL/LOW) for the valve's assigned tanks.
- Ensure that the shared skill applies the predefined level changes exactly as defined for the valve and comparison state.
- Verify that no tank level falls below 0 after adjustments.

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Changes are applied to all tanks simultaneously
- Negative tank levels are clamped to 0

## Output
The updated water levels of all four tanks [A, B, C, D] after applying the valve-specific adjustments based on the comparison state
