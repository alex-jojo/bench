---
name: multi-select-ol02-r10
description: |
  Onboarding Letter Section Inclusion Rules with Reuse
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines required onboarding letter sections by reusing shared inclusion logic from `section-inclusion-rules` to enforce atomic section requirements based on employee attributes.

## When to Use
Triggered when determining onboarding letter sections based on employee attributes, delegating section inclusion logic to `section-inclusion-rules`.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision

## Workflow
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section rules]
- Delegate section inclusion decisions to `section-inclusion-rules` for exact attribute-based requirements
- Ensure sections a (Position/Start Date) and b (Contact Info) are always included
- Follow shared rules for conditional sections d, e, f, c, and y

## Verification
- Confirm all required sections are included via shared logic
- Validate no duplicate sections exist
- Ensure fields match reference data when included

## Constraints / Guardrails
- Delegates section inclusion logic to `section-inclusion-rules` with exact attribute dependencies
- Maintains required sections a and b as mandatory
- No standalone section inclusion logic - all rules must come from shared skill

## Output
- List of required sections with correct field values from shared rules
- No duplicate sections
- All included sections meet policy conditions based on employee attributes
