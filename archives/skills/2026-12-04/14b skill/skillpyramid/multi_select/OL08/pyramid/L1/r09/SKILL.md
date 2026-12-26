---
name: multi-select-ol08-r09
description: |
  Relocation Section Inclusion with Delegated Evaluation
---

# Relocation Section Inclusion with Delegated Evaluation

## Purpose
Delegate section inclusion evaluation to [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation | provides: section inclusion logic] and apply relocation-specific workflows based on the resulting section requirements.

## When to Use
During onboarding letter generation when relocation-related sections need to be included based on work order attributes.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation | provides: section inclusion logic]
2. If section e (relocation details) is included in the evaluation result:
   a. Validate that *relocation_contact* and *relocation_deadline* fields are populated from the work order
   b. Confirm section e is appended to the draft with correct field values
3. Verify no duplicate sections are added through the shared evaluation process
4. Ensure sections a (position/start date) and b (contact info) are included as required

## Verification
Confirm section e is included when cross_city_move or support_requested is true, with fields populated from the work order. Validate no duplicate sections are added and always-required sections (a, b) are present.

## Constraints / Guardrails
- Section inclusion decisions are strictly delegated to the shared evaluation skill
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Relocation-specific validation (section e fields) must be explicitly confirmed after evaluation

## Output
Onboarding draft containing section e (relocation details) with *relocation_contact* and *relocation_deadline* fields when required, along with other sections determined by the shared evaluation skill.
