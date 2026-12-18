---
name: onboarding-section-selection-by-relocation-and-remote-conditions
description: |
  Determines required onboarding sections based on employee attributes related to relocation and remote work
---

# Onboarding Section Selection by Relocation and Remote Conditions

## Purpose
Determines required onboarding sections based on employee attributes related to relocation and remote work.

## When to Use
- When selecting sections for a new employee's onboarding workflow
- When support_requested or normally_remote attributes are known

## Inputs / Expected Context
- support_requested (boolean): Indicates if relocation support is requested
- normally_remote (boolean): Indicates if the employee works remotely
- cohort_training (boolean): Indicates if cohort training is required
- company_equipment (boolean): Indicates if company-provided equipment is issued
- cross_city_move (boolean): Indicates if the employee is moving cities

## Workflow
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section e (Relocation support) if support_requested is true
3. Add section f (Remote access) if normally_remote is true
4. Exclude sections c (Training schedule) and d (Equipment handover) when their respective conditions (cohort_training and company_equipment) are false
5. Never include sections x (Referral award) or y (Anniversary benefit) as they lack policy linkage to the provided facts

## Verification
- Confirm sections a and b are present in all cases
- Verify e is present only when support_requested = true
- Ensure f is present only when normally_remote = true
- Confirm absence of c and d when their conditions are false
- Validate absence of x and y in all scenarios

## Constraints / Guardrails
- Must follow the explicit policy linkage between facts and sections
- Cannot include sections without direct policy justification
- Must exclude c and d when their conditions are false
- Cannot assume requirements beyond the specified facts
- Must maintain the required order of section addition as per policy

## Output
- A set containing exactly the sections required by the employee's attributes
- Never includes sections x or y
- Always includes a and b
