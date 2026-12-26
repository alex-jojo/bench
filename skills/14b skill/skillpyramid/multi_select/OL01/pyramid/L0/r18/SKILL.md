---
name: multi-select-ol01-r18
description: |
  Provisional Skill: Section Selection Based on Onboarding Facts
---

### Provisional Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
1. **Relocation Support (e):**  
   - *Included if* `support_requested` is **true** (employee requested relocation support).  
   - *Observation:* In this case, `support_requested = true`, so section **e** must be added.  
   - *Evidence:* The employee explicitly requested relocation support in the initial request.  
   - *Exclusion:* No evidence rules out section **e**; it is required here.  

2. **Equipment Handover (d):**  
   - *Included if* `company_equipment` is **true** (company issues equipment).  
   - *Observation:* `company_equipment = true`, so section **d** must be added.  
   - *Evidence:* The initial request states the company will issue equipment.  
   - *Exclusion:* No evidence rules out section **d**; it is required here.  

3. **Remote Access (f):**  
   - *Included if* `normally_remote` is **true** (employee works remotely).  
   - *Observation:* `normally_remote = true`, so section **f** must be added.  
   - *Evidence:* The employee’s usual work arrangement is remote.  
   - *Exclusion:* No evidence rules out section **f**; it is required here.  

4. **Appointment (a):**  
   - *Included if* the task involves preparing a welcome letter (as in the initial request).  
   - *Observation:* Section **a** was added in the trajectory, but its necessity is unclear from the facts alone.  
   - *Alternative Explanation:* May be required by policy for all onboarding tasks, regardless of specific facts.  

**Untested Possibilities:**  
- **Onboarding Contact (b):** No evidence directly links this to the given facts.  
- **Training Schedule (c):** `cohort_training = false` (employee not attending training), but this does not rule out other training needs.  

**Excluded Alternatives:**  
- **Referral Award (x)** and **Anniversary Benefit (y):** No facts justify these sections in this case.  

**Unresolved Cases:**  
- The policy’s exact criteria for section **a** (Appointment) are unclear. It was added in the trajectory but may not be strictly required by the facts.  

**Cited Trajectory:**  
- In the example, sections **e** and **d** were omitted, leading to task failure. This confirms their necessity when `support_requested = true` and `company_equipment = true`, respectively.  

**Conclusion:**  
Always include **d**, **e**, and **f** when their corresponding facts are true. Verify **a**’s necessity against policy, and avoid **x** and **y** unless explicitly justified.
