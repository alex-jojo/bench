---
name: multi-select-ol06-r09
description: |
  Manages onboarding letter section inclusion with conditional logic using core employee details
---

# Multi-Select Onboarding Letter Section Inclusion

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes and policy rules, leveraging core employee details.

## When to Use
When preparing an onboarding letter for an employee with specific attributes that determine section requirements.

## Inputs / Expected Context
- Employee's position and start date (provided by core-employee-details)
- Employee's contact name and email address (provided by core-employee-details)
- Cohort training status (cohort_training)
- Cross-city move status (cross_city_move)
- Relocation support request (support_requested)
- Remote work status (normally_remote)
- Company equipment provision (company_equipment)

## Workflow
1. [reuse skill: core-employee-details | when: always | provides: core employee details]
2. If `cohort_training` is true, include section c (Training Session/Date)
3. If `cross_city_move` and `support_requested` are both true, include section e (Relocation Contact/Deadline)
4. If `normally_remote` is true, include section f (Access Slot)
5. If `company_equipment` is true, include section d (Company Equipment)
6. Exclude section g (Benefit Name) unless explicitly required by policy

## Verification
Confirm:
- Sections a and b are present from the core-employee-details skill
- Conditional sections (c, e, f, d) are included based on attribute values
- No duplicate sections exist in the draft
- Section g is omitted unless policy conditions are met

## Constraints / Guardrails
- Cannot omit sections a and b under any circumstances
- Conditional sections must follow exact attribute dependencies
- Must not include section g without explicit policy justification
- Reuse reference to core-employee-details skill must remain intact

## Output
A complete onboarding letter with required sections based on employee attributes and policy rules, including core employee details from the core-employee-details skill
