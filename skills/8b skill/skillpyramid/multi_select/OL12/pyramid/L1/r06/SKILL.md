---
name: multi-select-ol12-r06
description: |
  Conditional section inclusion based on employee attributes
---

# Conditional Section Inclusion

## Purpose
Includes optional sections in the onboarding letter based on employee attributes like remote work status and equipment provision.

## When to Use
When generating an onboarding letter for an employee with specific attributes that trigger conditional sections.

## Inputs / Expected Context
- Employee's attributes: normally_remote, company_equipment, cross_city_move, support_requested
- Reference data for conditional sections (d, f, etc.)

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `company_equipment` is true, include section d (handover details)
3. If `normally_remote` is true, include section f (access slot)
4. Exclude section x (referral_code) as it was unneeded in all trajectories

## Verification
Confirm conditional sections are included only when their respective attributes are true. Ensure no unneeded sections are present.

## Constraints / Guardrails
- Only include sections explicitly tied to attributes
- Do not add sections not referenced in successful trajectories
- Maintain exact field values from reference data

## Output
Onboarding letter with mandatory sections a/b and conditional sections d/f based on employee attributes
