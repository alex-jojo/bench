---
name: multi-select-ol12-r19
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**

1. **Appointment (a)** is required for all new hires, as it is foundational to onboarding.  
   - *Evidence*: Included in the draft and rewarded (Step 1).  

2. **Onboarding contact (b)** is mandatory to establish communication channels.  
   - *Evidence*: Included and rewarded (Step 2).  

3. **Training schedule (c)** is required when `cohort_training` is true.  
   - *Evidence*: Added and rewarded (Step 3), though the reward was 0, suggesting it may not be strictly required. However, the policy may tie it to cohort training.  

4. **Equipment handover (d)** is required when `company_equipment` is true.  
   - *Evidence*: **Not added** in the draft. This is a critical omission, as the employee will receive equipment.  

5. **Remote access (f)** is required when `normally_remote` is true.  
   - *Evidence*: Added (Step 5) but not rewarded. However, the policy may require it for remote workers regardless of reward.  

6. **Relocation support (e)** is **not required** when `support_requested` is false, even if `cross_city_move` is true.  
   - *Evidence*: Added (Step 4) and rewarded (1), but this may be an error. The policy likely ties relocation support to the employee’s explicit request, not just movement.  

7. **Referral award (x)** and **Anniversary benefit (y)** are **not required** in this context.  
   - *Evidence*: Added (Steps 6–7) and rewarded (y), but these are unrelated to the provided facts.  

**Unresolved Alternatives:**  
- The policy’s exact conditions for `training schedule (c)` and `relocation support (e)` are unclear. The reward for `c` was 0, but it was added, suggesting ambiguity.  
- The absence of `d` (equipment handover) is a clear failure, as `company_equipment` is explicitly true.  

**Conclusion:**  
Include **a, b, d, f** (Appointment, Onboarding contact, Equipment handover, Remote access). Exclude **e, x, y** (Relocation support, Referral award, Anniversary benefit). The draft must include `d` to satisfy the equipment condition and omit `e`, `x`, `y` due to lack of supporting facts.  

**Cited Trajectory:**  
- Step 3 (c) and Step 4 (e) show conflicting rewards, indicating policy ambiguity.  
- Outcome failure highlights the missing `d` and inclusion of `x`, `y` as errors.
