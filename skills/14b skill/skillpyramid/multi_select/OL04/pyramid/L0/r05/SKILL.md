---
name: multi-select-ol04-r05
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Relocation Support (Section e)** is required if `support_requested` is true, regardless of `cross_city_move`.  
   - *Evidence:* The employee requested relocation support (`support_requested = true`), so section **e** must be included. The example omitted this, contributing to task failure.  

2. **Equipment Handover (Section d)** is required if `company_equipment` is true.  
   - *Evidence:* The employee will receive company equipment (`company_equipment = true`), so section **d** is valid.  

3. **Remote Access (Section f)** is required if `normally_remote` is true.  
   - *Evidence:* The employee usually works remotely (`normally_remote = true`), so section **f** is valid.  

4. **Training Schedule (Section c)** is excluded if `cohort_training` is false.  
   - *Evidence:* The employee will not attend cohort training (`cohort_training = false`), so section **c** is unnecessary. The example incorrectly included it.  

5. **Referral Award (Section x)** and **Anniversary Benefit (Section y)** are unrelated to the provided facts and should be excluded unless other conditions apply.  
   - *Evidence:* No facts justify sections **x** or **y** in this case.  

**Unresolved Alternatives:**  
- The policy does not explicitly clarify whether **Appointment (a)** is required for all onboarding tasks. While included in the example, its necessity depends on unstated rules.  
- The role of **Onboarding Contact (b)** is not addressed in the facts or policy, so its applicability remains unresolved.  

**Excluded Possibilities:**  
- Sections **c**, **x**, and **y** are ruled out by the evidence (no training, no referral/anniversary context).  

**Trajectory Citations:**  
- The failure in the provided episode (`R05`) confirms that omitting **e** and including **x/y** leads to task failure.  
- Correct inclusion of **e** and exclusion of **c/x/y** would align with the facts and policy.  

**Applicability:**  
This skill applies to tasks where `support_requested`, `company_equipment`, and `normally_remote` are explicitly defined. Alternative explanations (e.g., hidden policy rules) remain possible but are not supported by the evidence.
