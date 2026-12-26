---
name: multi-select-ol05-r04
description: |
  Provisional Skill: Section Selection Based on Onboarding Facts
---

### Provisional Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
1. **Relocation Support (e)** is required when `support_requested` is true, regardless of `cross_city_move`.  
   - *Evidence:* The employee requested relocation support (`support_requested = true`), so section **e** was correctly added.  
   - *Excluded:* No evidence rules out `cross_city_move` affecting this, but the policy explicitly ties it to `support_requested`.

2. **Equipment Handover (d)** is required when `company_equipment` is true.  
   - *Evidence:* The company issues equipment (`company_equipment = true`), so section **d** was correctly added.  

3. **Remote Access (f)** is required when `normally_remote` is true.  
   - *Evidence:* The employee usually works remotely (`normally_remote = true`), so section **f** was correctly added.  

4. **Training Schedule (c)** is required when `cohort_training` is true.  
   - *Evidence:* The employee attends cohort training (`cohort_training = true`), but **c** was **not** added. This omission likely caused task failure.  

**Untested Possibilities:**  
- **Appointment (a)** and **Onboarding Contact (b)** may be standard for all onboarding workflows, but their necessity is not explicitly tied to the given facts.  
- **Referral Award (x)** and **Anniversary Benefit (y)** are unrelated to the provided facts and were **incorrectly** added.  

**Unresolved Alternatives:**  
- The policy does not clarify whether **a** or **b** are universally required. Their inclusion may depend on unstated rules.  
- The absence of **c** in the draft (despite `cohort_training = true`) suggests a gap in applying the policy to the facts.  

**Trajectory Citations:**  
- Step 1: Added **a** (untested, no reward).  
- Step 3: Added **d** (correct, reward = 1).  
- Step 4: Added **e** (correct, reward = 1).  
- Step 5: Added **f** (correct, reward = 1).  
- Step 6: Added **x** (unrelated, reward = 1).  
- Step 7: Added **y** (unrelated, reward = 1).  

**Conclusion:**  
The correct sections are **c, d, e, f**. The draft failed because **c** was missing and **x/y** were added unnecessarily. Future tasks should prioritize **c** when `cohort_training` is true and avoid sections unrelated to the facts.
