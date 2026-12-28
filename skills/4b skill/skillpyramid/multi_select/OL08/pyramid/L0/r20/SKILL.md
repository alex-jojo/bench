---
name: multi-select-ol08-r20
description: |
  Provisional Skill: Onboarding Sections Based on Employee Facts
---

### Provisional Skill: Onboarding Sections Based on Employee Facts

**Supported Rules:**
- **Appointment (a):** Required for new hires starting on a specific date (2027-10-11). The employee is new, so an appointment is necessary. **Included in the draft.**
- **Onboarding contact (b):** Mandatory for all new hires. **Included in the draft.**
- **Training schedule (c):** Required when the employee attends cohort training (cohort_training is true). **Not included in the draft (error).**
- **Equipment handover (d):** Not required when company_equipment is false (employee does not receive equipment). **Included in the draft (error).**
- **Relocation support (e):** Not required when support_requested is false (employee did not ask for support). **Included in the draft (error).**
- **Remote access (f):** Required when normally_remote is true (employee works remotely). **Included in the draft.**
- **Referral award (x):** Unrelated to the facts; no policy rule directly links it. **Included in the draft (untested).**
- **Anniversary benefit (y):** Unrelated to the facts; no policy rule directly links it. **Included in the draft (untested).**

**Evidence Rules Out:**
- **Equipment handover (d):** Company_equipment is false → no need for equipment handover. **Included in the draft (error).**
- **Relocation support (e):** Support_requested is false → no need for relocation support. **Included in the draft (error).**

**Untested Possibility:**
- **Training schedule (c):** Required when cohort_training is true. The policy may require it, but the trajectory omitted it. **Not included in the draft (error).**

**Unresolved Alternatives:**
- **Referral award (x) and Anniversary benefit (y):** No fact directly links these to the employee’s conditions. Their inclusion depends on untested policy rules. **Included in the draft (untested).**

**Conclusion:**  
The correct sections are **a, b, c, f, x, y**. The trajectory erroneously included **d** (equipment handover) and **e** (relocation support), which are ruled out by the facts. **Training schedule (c)** was omitted, though it is likely required by the policy. **x** and **y** are untested and may or may not apply.
