---
name: multi-select-ol11-r01
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Relocation Support (e):** If `support_requested` is true, section **e** ("Relocation support") is required. The employee explicitly requested relocation support, so this section must be included.  
- **Remote Access (f):** If `normally_remote` is true, section **f** ("Remote access") is required. The employee usually works remotely, so this section must be included.  
- **Training Schedule (c):** If `cohort_training` is false, section **c** ("Training schedule") is **not required**. The employee will not attend cohort training, so this section should be excluded.  
- **Referral Award (x):** Section **x** is unrelated to the facts provided (no mention of referrals or awards). Its inclusion here is **untested** and **not justified** by the policy.  

**Observations from Trajectory R01:**  
- The draft included **a** ("Appointment"), **b** ("Onboarding contact"), **c** ("Training schedule"), and **x** ("Referral award"), but **excluded e** and **f**.  
- The task failed because **e** (required due to `support_requested = true`) and **f** (required due to `normally_remote = true`) were omitted.  
- Section **x** was added but has no evidence linking it to the request.  

**Unresolved Alternatives:**  
- The policy does not clarify whether **a** ("Appointment") or **b** ("Onboarding contact") are universally required. Their inclusion here may be valid but cannot be confirmed by the given facts.  
- The exclusion of **d** ("Equipment handover") is correct, as `company_equipment = false`.  

**Conclusion:**  
Always include **e** when `support_requested = true` and **f** when `normally_remote = true`. Exclude **c** if `cohort_training = false`. Avoid adding sections like **x** unless explicitly justified by the request.
