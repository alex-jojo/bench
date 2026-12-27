---
name: multi-select-ol01-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The observations establish that sections **a (Appointment)**, **c (Training schedule)**, **f (Remote access)**, **x (Referral award)**, and **y (Anniversary benefit)** are added based on the employee’s moving status (cross_city_move = true), company equipment issuance (company_equipment = true), and absence of cohort training (cohort_training = false). The evidence rules out **e (Relocation support)** because the employee did not request it (support_requested = false).  

**Supported Rules:**  
- **a (Appointment):** Required for scheduling the welcome letter, as the employee is moving.  
- **c (Training schedule):** Added despite no cohort training, possibly for non-cohort training needs.  
- **f (Remote access):** Included even though the employee usually works on-site (normally_remote = false), suggesting flexibility in policy.  
- **x (Referral award) and y (Anniversary benefit):** Added without explicit policy ties to the facts, indicating unresolved alternatives.  

**Unresolved Alternatives:**  
- **c (Training schedule):** The employee’s lack of cohort training does not definitively rule out other training-related sections.  
- **f (Remote access):** The on-site work preference (normally_remote = false) does not conclusively exclude remote access.  

**Conclusion:**  
The trajectory confirms the inclusion of sections **a, c, f, x, y** as per the policy, but untested possibilities remain for **c** and **f**. The final draft includes all required sections, aligning with the task’s success.

# Multi-Select Onboarding Sections

## Purpose
Add onboarding sections based on employee facts and policy rules.

## When to Use
When determining which onboarding sections to include based on employee attributes like moving status, equipment issuance, and remote work preferences.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote | provides: a, c, d, f]
[reuse skill: onboarding-requirements | when: cross_city_move | provides: a]
[reuse skill: onboarding-requirements | when: support_requested | provides: e]
[reuse skill: onboarding-requirements | when: company_equipment | provides: d]
[reuse skill: onboarding-requirements | when: normally_remote | provides: f]
[reuse skill: onboarding-requirements | when: cross_city_move | provides: a]
[reuse skill: onboarding-requirements | when: company_equipment | provides: d]
[reuse skill: onboarding-requirements | when: normally_remote | provides: f]

## Verification
Check that sections a, c, d, f are added based on the employee’s facts, and x, y are included without explicit policy ties.

## Constraints / Guardrails
- Only add sections when their corresponding facts are true.
- Do not include sections without explicit policy support.
- Maintain consistency with the provided facts and policy rules.

## Output
Sections a, c, d, f, x, y added based on employee attributes and policy rules.
