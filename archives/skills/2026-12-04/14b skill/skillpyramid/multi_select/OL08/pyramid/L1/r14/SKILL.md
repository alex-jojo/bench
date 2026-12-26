---
name: multi-select-ol08-r14
description: |
  Determine referral code section inclusion based on company equipment flag using shared evaluation logic
---

# Determine Referral Code Section Inclusion Based on Company Equipment

## Purpose
Decide whether to include section x (referral code) in the onboarding letter based on the `company_equipment` flag using a shared evaluation framework.

## When to Use
When evaluating section inclusion for the referral code (section x) during onboarding letter generation, specifically when the `company_equipment` flag is false.

## Inputs / Expected Context
- Work order with `company_equipment` flag value
- Section inclusion policy rules (managed by shared evaluation skill)

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: evaluating company_equipment flag | provides: section inclusion determination]
2. If `company_equipment: false`, the shared evaluation logic excludes section x (referral code)
3. If `company_equipment: true`, the shared evaluation logic includes section x (referral code)
4. Validate no duplicate sections are added through the shared evaluation process

## Verification
Confirm section x is excluded when `company_equipment: false` by cross-referencing with the shared evaluation logic's output.

## Constraints / Guardrails
- Relies entirely on shared evaluation logic for flag-to-section mapping
- No duplicate sections allowed in final draft
- Must align with the shared skill's rule that section x is excluded when `company_equipment: false`

## Output
Section x (referral code) inclusion decision based on `company_equipment` flag evaluation through the shared evaluation framework
