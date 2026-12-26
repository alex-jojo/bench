---
name: onboarding-letter-section-inclusion-policy
description: |
  Determine required onboarding letter sections based on work order attributes
---

# Onboarding Letter Section Inclusion Policy

## Purpose
Establish a consistent policy for including or excluding sections in onboarding letters based on work order flags and reference data fields

## When to Use
When generating onboarding letters for new employees, particularly when work order attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) influence section requirements

## Inputs / Expected Context
- Work order flags: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Reference data containing fields for all potential sections
- Policy rules governing section inclusion based on attribute combinations

## Workflow
1. Always include sections a (position/start date) and b (contact info) regardless of attributes
2. Include section c (training details) if cohort_training is true
3. Include section d (handover method/date) if company_equipment is true
4. Include section e (relocation details) if cross_city_move is true or support_requested is true
5. Include section f (access slot) if normally_remote is true
6. Verify all required sections are included with correct field values from reference data
7. Exclude sections not triggered by any attribute combinations

## Verification
- Confirm sections a and b are always present
- Validate conditional sections (c, d, e, f) match attribute values
- Ensure no duplicate sections are included
- Check that all required sections based on attributes are present

## Constraints / Guardrails
- Task failure occurs if required sections are missing or incorrect
- Duplicates do not count toward task success
- Sections not triggered by any attribute combinations must be excluded
- Field values must exactly match reference data

## Output
A complete onboarding letter draft containing exactly one copy of every required section with all fields correctly populated from the work order reference data
