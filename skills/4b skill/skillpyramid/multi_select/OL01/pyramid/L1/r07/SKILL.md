---
name: multi-select-ol01-r07
description: |
  Skill Output with reuse reference to onboarding-requirements
---

# Multi-Select Onboarding Sections

## Purpose
Delegates section selection based on employee facts using a canonical requirements skill.

## When to Use
When determining required onboarding sections based on employee attributes like cohort training, equipment issuance, remote work status, and relocation requests.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: employee's facts | provides: sections a, c, d, f]
```

```text
name: onboarding-requirements
description: Onboarding requirements based on employee facts

### Skill Output

The trajectory establishes that the required sections are **a (Appointment)**, **c (Training schedule)**, **d (Equipment handover)**, and **f (Remote access)** based on the employee's facts:  
- **a** is required for a specific start date (2027-05-31).  
- **c** is required because the employee will attend cohort training (cohort_training = true).  
- **d** is required because the company will issue equipment (company_equipment = true).  
- **f** is required because the employee usually works remotely (normally_remote = true).  

**Rules applied:**  
- **a** is added for scheduling the welcome letter.  
- **c** is added for cohort training participation.  
- **d** is added for company equipment issuance.  
- **f** is added for remote work status.  

**Excluded sections:**  
- **b (Onboarding contact)**: No direct fact links it to the employee’s status.  
- **e (Relocation support)**: Excluded because the employee is not moving (cross_city_move = false) despite requesting support.  
- **x (Referral award)** and **y (Anniversary benefit)**: Not required by the facts.  

**Policy alignment:**  
The sections are added strictly based on the provided facts, ensuring no untested possibilities are included. The final draft contains exactly the required sections.
