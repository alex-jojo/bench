---
name: onboarding-letter-section-policy
description: |
  High-level policy for determining onboarding letter sections based on attribute combinations
---

# Onboarding Letter Section Inclusion Policy

## Purpose
Determines which sections of an onboarding letter are required based on employee attributes and their combinations.

## When to Use
This policy applies when generating onboarding letters for new employees with specific attribute values. It dictates which sections to include based on the interplay of up to two attributes from the following set: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.

## Inputs / Expected Context
- Employee attribute values (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
- Reference data containing section field values
- Work order specifying required sections

## Workflow
1. Evaluate attribute combinations (up to two attributes) to determine required sections
2. Always include sections a (position/start date) and b (contact details)
3. Conditionally include other sections based on attribute triggers:
   - Section c (training) if cohort_training is true
   - Section d (handover) if company_equipment is true
   - Section e (relocation) if support_requested is true
   - Section f (access slot) if normally_remote is true
4. Exclude sections not triggered by any attribute combination
5. Ensure sections are included exactly once (no duplicates)

## Verification
- Confirm all required sections are present with correct field values
- Validate no unneeded sections are included
- Ensure no duplicate sections exist in the final draft

## Constraints / Guardrails
- Maximum of two attributes can determine section inclusion
- Sections must be included exactly once
- Always required sections (a and b) must be present regardless of attributes
- Incorrect field values invalidate section inclusion
- Duplicate sections result in task failure

## Output
A complete onboarding letter containing exactly the required sections with accurate field values based on the employee's attributes.
