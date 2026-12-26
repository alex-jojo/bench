---
name: multi-select-ol05-r02
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Training schedule (c)** is required if *cohort_training* is true.  
- **Equipment handover (d)** is required if *company_equipment* is true.  
- **Relocation support (e)** is required if *support_requested* is true.  

**Observations:**  
- The employee requested relocation support (*support_requested = true*), so **e** is included.  
- The employee will attend cohort training (*cohort_training = true*), so **c** is included.  
- The company will issue equipment (*company_equipment = true*), so **d** is included.  

**Unresolved Alternatives:**  
- **Appointment (a)** and **Remote access (f)** were added but lack direct evidence from the facts. *normally_remote = false* rules out remote access (*f*), but the reward suggests it might be conditionally required.  
- **Anniversary benefit (y)** is not supported by any fact and was incorrectly added.  

**Excluded Possibilities:**  
- **Onboarding contact (b)** and **Referral award (x)** are not mentioned in the facts or policy, so they are not required here.  

**Trajectory Evidence:**  
- Steps 1–5 added **a, c, d, e, f**, with rewards for **c, d, e** (aligned with facts).  
- Step 6 added **y** (unrelated to facts) and submitted, leading to *task_success = false*.  

**Conclusion:**  
Only sections directly tied to the five facts (*cohort_training, company_equipment, support_requested, cross_city_move, normally_remote*) should be added. **a, f, y** are untested and unvalidated in this case.
