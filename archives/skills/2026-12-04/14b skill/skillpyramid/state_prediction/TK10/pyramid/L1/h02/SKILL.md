---
name: state-prediction-tk10-h02
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (H02-specific rules)
---

# Valve Action Effects Based on Tank Comparisons (H02-specific rules)

## Purpose
Apply H02-specific valve action rules to predict tank level changes based on tank comparisons using a reusable comparison adjustment mechanism.

## When to Use
When processing valve actions in trajectory H02, where specific tank comparison rules govern level adjustments.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action occurs | provides: updated tank levels based on comparison rules]
2. Apply H02-specific overrides for untested scenarios:
   - For V1's HIGH case (A > B), B is decreased by 1 and D increased by 1 (assumed based on pattern)
   - For V2's EQUAL/LOW cases (B = C or B < C), no changes observed in H02 (assume no adjustments)
   - For V3's HIGH case (C > D), D is decreased by 1 (assumed based on pattern)

## Verification
- Confirm the shared skill's output matches H02 rules for tested cases
- Validate assumptions for untested scenarios against H02 patterns
- Ensure no tank levels fall below 0

## Constraints / Guardrails
- Only applies to trajectory H02's observed rules
- Unresolved cases use pattern-based assumptions (not verified)
- Delegates core comparison logic to shared skill

## Output
The updated water levels of all four tanks [A, B, C, D] after applying H02-specific adjustments
