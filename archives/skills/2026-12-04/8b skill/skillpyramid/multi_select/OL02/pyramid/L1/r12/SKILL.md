---
name: multi-select-ol02-r12
description: |
  Delegates section inclusion logic to shared rules skill
---

# Multi-Select OL02 R12

## Purpose
Redirects section inclusion decisions to the canonical section-inclusion-rules skill.

## When to Use
Triggered when determining onboarding letter sections based on employee attributes.

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, normally_remote, cohort_training, company_equipment

## Workflow
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion rules]

## Verification
- Confirm reference to shared skill is present
- Validate no duplicate section logic exists

## Constraints / Guardrails
- Must reference exactly one shared skill
- Cannot reimplement section inclusion conditions
- Preserves all original attribute dependencies

## Output
- Delegation to canonical section inclusion rules
- No standalone section logic
- Maintains original attribute dependency relationships
