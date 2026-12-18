---
name: multi-select-ol10-r06
description: |
  Provisional Skill: Onboarding Section Selection Rules
---

### Provisional Skill: Onboarding Section Selection Rules

**Supported Rules:**
1. **Section "a" (Appointment)** is always required for onboarding workflows, regardless of other conditions (confirmed by reward in step 1).
2. **Section "c" (Training schedule)** is required when cohort training is not attended (cohort_training = false). The example added it despite the fact, but the policy may allow it as an exception or dependency on other factors (unresolved).
3. **Section "d" (Equipment handover)** is required when company_equipment = true (confirmed by reward in step 3).
4. **Section "e" (Relocation support)** is excluded when cross_city_move = false and support_requested = false (evidence rules it out in this case). The example added it but received no reward, indicating it was unneeded.
5. **Section "x" (Referral award)** and **"y" (Anniversary benefit)** are untested possibilities. The example added them but received no reward for "y" and a reward for "x," suggesting they may depend on unobserved conditions or policies not aligned with the given facts.

**Unresolved Alternatives:**
- The inclusion of "c" (Training schedule) despite cohort_training = false may depend on additional criteria not specified in the policy.
- "x" (Referral award) could be conditionally required if the employee meets unmentioned criteria (e.g., referral source).

**Trajectory Evidence:**
- Step 4 (adding "e") was rewarded but later invalidated by the final outcome (task_success = false), confirming it was unneeded.
- Step 6 (adding "y") received no reward, aligning with its exclusion based on the employee's new status. 

This skill applies to cases where company_equipment = true, cross_city_move = false, and support_requested = false, but requires further validation for "c" and "x."
