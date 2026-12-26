---
name: multi-select-ol08-r06
description: |
  Onboarding Section Inclusion Based on Mandatory Fields and Flag Evaluation
---

# Onboarding Section Inclusion Based on Mandatory Fields and Flag Evaluation

## Purpose
Determine required onboarding letter sections by checking for mandatory work order fields and delegating flag-based evaluations to a shared skill.

## When to Use
When generating onboarding letters and the work order includes mandatory fields like `position`, `start_date`, `contact_name`, `contact_email`, `handover_method`, `handover_date`, and `access_slot`.

## Inputs / Expected Context
- Work order with mandatory fields present
- Attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules

## Workflow
1. Confirm presence of mandatory fields (`position`, `start_date`, `contact_name`, `contact_email`, `handover_method`, `handover_date`, `access_slot`) in the work order.
2. [reuse skill: evaluate-flags-for-section-inclusion | when: mandatory fields present | provides: required sections based on flag evaluation]
3. Validate no duplicate sections are added
4. Compile final list of required sections, ensuring mandatory sections (a, b, d, f) are included via the shared skill's always-required logic

## Verification
Confirm mandatory fields are present and that the shared skill correctly identifies required sections (including a, b, d, f as always required) based on flag states.

## Constraints / Guardrails
- Mandatory fields must be present for sections to be required
- Delegation to shared skill only occurs when mandatory fields are detected
- Always-required sections (a, b, d, f) are guaranteed via shared skill's policy
- No duplicate sections allowed in final draft

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on mandatory field presence and flag evaluation via the shared skill.
