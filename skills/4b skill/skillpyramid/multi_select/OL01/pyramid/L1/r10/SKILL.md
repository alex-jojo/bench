---
name: multi-select-ol01-r10
description: |
  Skill Output
---

### Skill Output

The trajectory establishes that **"Appointment" (a)** and **"Remote access" (f)** are supported by the evidence, as the employee is new and works remotely. However, **"Relocation support" (e)** is an untested possibility, as the employee requested relocation support (support_requested = true), but it was not included in the final draft. 

**Rules established by evidence:**
- **"Equipment handover" (d)** is ruled out because company_equipment = false.
- **"Training schedule" (c)** is ruled out because cohort_training = false.
- **"Referral award" (x)** and **"Anniversary benefit" (y)** are untested and not required by the facts.

**Unresolved alternatives:**
- **"Relocation support" (e)** may be required due to support_requested = true, but its inclusion was not confirmed in the trajectory. Alternative explanations for the submission’s failure include the omission of "e" despite its potential relevance. 

The final draft included sections that align with some facts but missed "e," which could have been required based on the policy.

[reuse skill: onboarding-requirements | when: fact is true | provides: section addition]

# Multi-Select OL01 R10

## Purpose
Determine which onboarding sections to add based on employee facts and policy.

## When to Use
When assessing which onboarding sections are required for an employee based on their attributes and company policy.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
1. Check if cohort_training is true. If so, add "Training schedule" (c).
2. Check if company_equipment is true. If so, add "Equipment handover" (d).
3. Check if normally_remote is true. If so, add "Remote access" (f).
4. Check if a specific start date is provided. If so, add "Appointment" (a).
5. Check if support_requested is true and cross_city_move is false. If so, add "Relocation support" (e).
6. Use [reuse skill: onboarding-requirements | when: fact is true | provides: section addition] to validate all decisions.

## Verification
Confirm that all added sections match the employee's facts and policy requirements.

## Constraints / Guardrails
- Only add sections when their corresponding fact is true.
- Do not add sections for untested possibilities.
- Ensure "Relocation support" (e) is added only if support_requested is true and cross_city_move is false.

## Output
A list of onboarding sections added based on the employee's attributes and company policy.
