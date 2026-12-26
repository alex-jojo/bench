---
name: multi-select-ol08-r08
description: |
  Provisional Skill for Onboarding Letter Section Inclusion using shared evaluation logic
---

# Provisional Skill for Onboarding Letter Section Inclusion

## Purpose
Determine required onboarding letter sections by reusing flag evaluation logic for section inclusion rules

## When to Use
During onboarding letter generation when needing to evaluate which sections to include based on work order attributes

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
[reuse skill: evaluate-flags-for-section-inclusion | when: evaluating section inclusion rules | provides: list of required section IDs]
1. Verify work order contains all required attribute flags
2. Confirm section inclusion policy rules are available
3. Execute reuse reference to evaluate-flags-for-section-inclusion
4. Validate output sections match expected format (a, b, c, d, e, f)
5. Cross-reference output with work_order reference data for correctness

## Verification
Confirm output sections match expected list from reuse reference execution and validate against work_order reference data

## Constraints / Guardrails
- Must use reuse reference for section evaluation logic
- Output sections must match format specified by evaluate-flags-for-section-inclusion
- Always-required sections (a, b) must appear in output regardless of flags

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules via reuse reference
