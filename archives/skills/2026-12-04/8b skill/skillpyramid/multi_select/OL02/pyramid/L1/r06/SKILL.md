---
name: multi-select-ol02-r06
description: |
  Onboarding Letter Section Inclusion Rules with Reuse
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines required onboarding letter sections by reusing shared inclusion logic from section-inclusion-rules.

## When to Use
Triggered when determining onboarding letter sections for employees with specific attributes.

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, normally_remote, cohort_training, company_equipment

## Workflow
[reuse skill: section-inclusion-rules | when: attribute-based section inclusion | provides: validated section list]
1. Delegate section inclusion logic to section-inclusion-rules
2. Ensure sections are written exactly once per policy
3. Validate no duplicate sections exist

## Verification
- Confirm sections match section-inclusion-rules output
- Validate no duplicate entries
- Check fields match reference data when included

## Constraints / Guardrails
- Must use section-inclusion-rules for inclusion decisions
- Cannot reimplement conditional logic
- Maintains policy constraints from shared skill

## Output
- List of required sections with correct field values
- No duplicate sections
- All included sections meet policy conditions
