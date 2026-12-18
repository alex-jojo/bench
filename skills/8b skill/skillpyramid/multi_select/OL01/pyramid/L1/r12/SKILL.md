---
name: multi-select-ol01-r12
description: |
  Onboarding section selection with equipment and support requirements
---

# Onboarding Section Selection

## Purpose
Determines required onboarding sections based on equipment provisions, relocation needs, and work location parameters.

## When to Use
When configuring onboarding workflows for new employees with equipment needs or relocation requests.

## Inputs / Expected Context
- company_equipment (boolean)
- support_requested (boolean)
- cross_city_move (boolean)
- normally_remote (boolean)

## Workflow
1. [reuse skill: appointment-scheduling | when: cross_city_move is true and normally_remote is false | provides: Appointment (a)]
2. If company_equipment is true, add section d ("Equipment handover")
3. If support_requested is true, add section e ("Relocation support")
4. If cross_city_move is true and normally_remote is false, also add section c ("Training schedule")
5. Sections f ("Remote access"), y ("Anniversary benefit"), and x ("Referral award") remain untested possibilities

## Verification
Confirm that required sections are included based on policy conditions while maintaining the mandatory appointment scheduling through the reused skill.

## Constraints / Guardrails
- Must include appointment scheduling when cross-city movement occurs for on-site employees
- Equipment handover is required when company_equipment is true
- Relocation support is mandatory when requested
- Untested sections should not be assumed necessary without explicit policy justification

## Output
Curated list of required onboarding sections with mandatory appointment scheduling for applicable cases
