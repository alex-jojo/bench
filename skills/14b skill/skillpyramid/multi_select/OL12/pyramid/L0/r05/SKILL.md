---
name: multi-select-ol12-r05
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**  
- **Section `a` (Appointment)** is required for all new hires, as it is foundational to onboarding.  
- **Section `b` (Onboarding contact)** is always needed to assign a point of contact, regardless of other factors.  
- **Section `c` (Training schedule)** is required when cohort training is not attended (`cohort_training: false`), as the employee must still have a structured training plan.  

**Exclusions from Evidence:**  
- **Section `e` (Relocation support)** is **ruled out** because `support_requested: false` and `company_equipment: false` indicate no relocation or equipment needs. Adding `e` in this case is an **untested possibility** (unsupported by the policy's fixed rules).  
- **Section `d` (Equipment handover)** is excluded due to `company_equipment: false`.  

**Unresolved Alternatives:**  
- The absence of `f` (Remote access) may be valid or invalid depending on unstated policy rules. While `normally_remote: true`, the policy does not explicitly link this fact to `f`.  
- **Section `x` (Referral award)** and `y` (Anniversary benefit) are unrelated to the request and were not tested.  

**Observations from Trajectory (R05):**  
- Adding `e` earned a reward but did not contribute to task success, indicating it was unnecessary.  
- The draft lacked `f` (Remote access), which might be required if the policy implicitly ties `normally_remote: true` to `f`, though this remains unconfirmed.  

**Conclusion:**  
The correct draft likely includes `a`, `b`, `c`, and potentially `f`, but the policy’s fixed rules must be consulted to confirm. Avoid adding `e` when `support_requested: false`.
