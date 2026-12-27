---
name: multi-select-ol01-r11
description: |
  Provisional Skill: Based on the trajectory, the observations establish the following:
---

# Provisional Skill: Multi-Select Onboarding Sections

## Purpose
Determine which onboarding sections to add based on employee facts and policy.

## When to Use
When assessing an employee's onboarding requirements through factual data.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote | provides: a, c, d, f]  
- Add sections a (Appointment), c (Training schedule), d (Equipment handover), and f (Remote access) when their corresponding facts are true.  
- Exclude section b (Onboarding contact) as it has no direct fact linkage.  
- Exclude section e (Relocation support) when cross_city_move = false and support_requested = false.  
- Exclude sections x (Referral award) and y (Anniversary benefit) as they are not required by the facts.  

## Verification
Confirm that the draft contains exactly the required sections based on the facts.

## Constraints / Guardrails
- Only add sections explicitly mandated by the facts.  
- Do not include untested possibilities.  
- Maintain policy alignment with the provided facts.  

## Output
A draft of onboarding sections containing exactly the required IDs based on the employee's facts.
