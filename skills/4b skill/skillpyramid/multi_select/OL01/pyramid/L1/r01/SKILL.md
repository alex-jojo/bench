---
name: multi-select-ol01-r01
description: |
  Skill Output
---

### Skill Output

The trajectory establishes that **sections a (Appointment)**, **c (Training schedule)**, **d (Equipment handover)**, and **f (Remote access)** are supported by the facts:  
- **a** is added because the employee has a specific start date (2027-05-31).  
- **c** is added because the employee will attend cohort training (cohort_training = true).  
- **d** is added because the company will issue equipment (company_equipment = true).  
- **f** is added because the employee usually works remotely (normally_remote = true).  

[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote, start_date | provides: a, c, d, f]

**Evidence rules out**: Section **e (Relocation support)** is excluded because the employee is not moving (cross_city_move = false) and has not requested support (support_requested = false).  

**Policy alignment**: The sections are added strictly based on the provided facts, ensuring no untested possibilities are included. The final draft contains exactly the required sections.
