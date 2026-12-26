---
name: state-prediction-tk09-h11
description: |
  Skill: Valve Action Outcomes from Trajectory H11 (using shared comparison logic)
---

# Valve Action Outcomes from Trajectory H11

## Purpose
Apply trajectory-specific valve effect rules using the shared comparison and effect determination mechanism.

## When to Use
When executing valve actions from trajectory H11 with known comparison-state-specific rules.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Trajectory-specific effect rules mapping (comparison state → tank deltas)

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: valve opened with comparison rules | provides: updated water levels]
   - Pass current levels, valve, and trajectory-specific effect rules to the shared skill
2. Return the updated water levels from the shared skill's execution

## Verification
- Confirm trajectory-specific rules are correctly passed to the shared skill
- Validate that the shared skill's output matches expected deltas from H11 observations
- Ensure negative levels are clamped to 0 as required

## Constraints / Guardrails
- Only applies to trajectory H11's observed comparison-state rules
- Requires explicit effect rules for each valve/comparison state combination
- Does not handle unresolved cases from H11 (no rules defined)

## Output
Updated water levels [A, B, C, D] after applying trajectory H11's valve effect rules through the shared comparison mechanism
