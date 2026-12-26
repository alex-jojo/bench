---
name: state-prediction-tk04-h02
description: |
  Provisional Skill for Valve Actions
---

# Provisional Skill for Valve Actions

## Purpose
Apply valve-specific water level changes based on observed patterns from trajectory H02, delegating tank comparisons to a shared operation.

## When to Use
When executing valve actions (V1, V2, or V3) and applying level changes based on the specific rules observed in H02.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. Identify the valve being opened (V1, V2, or V3).
2. [reuse skill: tank-comparison-based-valve-effect | when: valve opened | provides: updated water levels]
3. Clamp any resulting negative levels to 0.

## Verification
Confirm that the resulting levels match the observed behavior from H02 for the specific valve and comparison state (e.g., V1 LOW increases B by 1, V2 HIGH modifies A/B/C).

## Constraints / Guardrails
- Only the specified valve is active (others remain closed)
- Negative tank levels are clamped to 0
- Unobserved cases (e.g., V1 LOW in step 5 of H02) may not follow deterministic rules
- Specific change patterns are defined in the shared skill `tank-comparison-based-valve-effect`

## Output
Modified water levels [A', B', C', D'] after applying the valve's effect based on observed patterns from H02
