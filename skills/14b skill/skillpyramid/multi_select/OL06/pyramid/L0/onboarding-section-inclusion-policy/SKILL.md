---
name: onboarding-section-inclusion-policy
description: |
  Determine required sections for onboarding letters based on work order flags and reference data fields, reusing rules from multi-select-ol06-r20 and other provisional skills
---

# Onboarding Section Inclusion Policy

## Purpose
Define rules for including sections in onboarding letters based on work order attributes and reference data fields, leveraging reusable rules from multi-select-ol06-r20 and other provisional skills.

## When to Use
During onboarding letter preparation to determine which sections to include based on employee attributes and provided data, using established conditional rules from narrower skills.

## Inputs / Expected Context
- Work order flags: company_equipment, cross_city_move, normally_remote, support_requested, cohort_training
- Reference data fields present in work_order.reference

## Workflow
1. **Reuse rules from [reuse skill: multi-select-ol06-r20 | when: support_requested, normally_remote | provides: section inclusion for a, b, e, f]**:
   - Sections **a** (position/start date) and **b** (contact info) are always required.
   - Section **e** (relocation contact/deadline) is included when `support_requested` is **true**.
   - Section **f** (access slot) is included when `normally_remote` is **false**.

2. **Reuse rules from [reuse skill: multi-select-ol06-r01 | when: company_equipment | provides: section inclusion for d]**:
   - Section **d** (handover method/date) is included when `company_equipment` is **true**.

3. **Include other sections** only if their required fields are explicitly present in work_order.reference.

4. **Exclude sections** if their triggering flags are false and no corresponding fields exist in reference data.

5. **Avoid duplicates** by writing each section exactly once.

## Verification
- Confirm sections a and b are present (per multi-select-ol06-r20).
- Validate conditional sections (d, e, f) match flag states.
- Ensure no duplicate sections are included.
- Verify all included sections have required fields from reference data.
- Confirm section d is included when `company_equipment` is true (per multi-select-ol06-r01).

## Constraints / Guardrails
- Duplicate sections automatically invalidate the letter.
- Sections may depend on at most two attributes (e.g., `cross_city_move` + `support_requested` for section e).
- Do not assume flag-based exclusions without explicit policy confirmation.
- Ensure all sections from referenced skills are applied correctly.

## Output
A complete onboarding letter draft containing exactly the required sections with correct field values, no duplicates, and all conditional requirements satisfied, leveraging reusable rules from multi-select-ol06-r20 and other provisional skills.
