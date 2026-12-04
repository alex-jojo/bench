---
name: state-prediction-tk09-h02
description: |
  Provisional Skill for Valve Actions using shared comparison logic
---

# Valve Action Prediction with Shared Logic

## Purpose
Predict tank level changes after opening a specific valve using predefined rules from trajectory H02 and shared comparison logic.

## When to Use
When executing a single valve action (V1, V2, or V3) and applying trajectory-specific rules for level changes observed in H02.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH) from trajectory H02

## Workflow
1. Identify the valve to open (V1, V2, or V3).
2. Retrieve the predefined effect rules for the valve from trajectory H02.
3. [reuse skill: valve-comparison-effect-determination | when: valve action | provides: tank level changes based on comparison]
4. Apply the resulting water levels from the shared skill to the system state.

## Verification
- Confirm the correct valve was selected and its associated rules were retrieved.
- Validate the shared skill's output matches the expected level changes for the given comparison state.
- Ensure no tank level is negative after clamping.

## Constraints / Guardrails
- Only one valve can be opened at a time.
- Effect rules are limited to those observed in trajectory H02.
- Negative tank levels are clamped to 0 by the shared skill.

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons and trajectory-specific rules.
