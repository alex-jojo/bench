---
name: multi-select-ol01-r04
description: |
  Skill Output
---

### Skill Output  

**Supported Rules**  
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote, and start_date are true | provides: add sections a, c, d, f based on employee facts]  
- **Appointment (a)** is required because the employee starts on a specific date (2027-06-21), necessitating scheduling.  
- **Training schedule (c)** is required because the employee will attend cohort training (cohort_training = true).  
- **Equipment handover (d)** is included despite company_equipment = false, suggesting the policy allows it regardless of equipment issuance.  
- **Remote access (f)** is excluded despite normally_remote = true, possibly because the policy requires remote access only when company_equipment is true (which is false here).  

**Evidence Rules Out**  
- **Relocation support (e)** is excluded despite support_requested = true, as the employee is not moving (cross_city_move = false). The policy likely ties relocation support to cross-city moves.  
- **Referral award (x)** and **Anniversary benefit (y)** are added, indicating the policy permits these sections independently of other facts.  

**Unresolved Alternatives**  
- **Relocation support (e)** might still be required if the policy allows it for non-movers, but the evidence (cross_city_move = false) rules it out.  
- **Remote access (f)** could be required if the policy mandates it for remote workers regardless of equipment, but the evidence (company_equipment = false) suggests it is not.  

**Preserved Alternatives**  
- **Equipment handover (d)** and **Referral award (x)** are included, but their inclusion is not strictly tied to the facts, leaving room for policy flexibility.  
- **Anniversary benefit (y)** is added, but its applicability to a new employee is untested and not explicitly required by the facts.  

**Trajectory Cite**  
Sections `a`, `b`, `c`, `d`, `x`, and `y` were added, while `e` and `f` were excluded. The successful submission confirms these sections meet the policy’s conditions based on the provided facts.
