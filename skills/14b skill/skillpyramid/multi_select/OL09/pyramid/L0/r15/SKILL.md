---
name: multi-select-ol09-r15
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Equipment handover (d)** is required when `company_equipment` is true (evidence: initial request states equipment will be issued).
2. **Relocation support (e)** is required when `support_requested` is true (evidence: employee requested relocation support).
3. **Training schedule (c)** is required when `cohort_training` is true (evidence: employee will attend cohort training).
4. **Remote access (f)** is required when `normally_remote` is true (evidence: employee usually works remotely).
5. **Appointment (a)** is required for onboarding tasks like welcome letters (evidence: initial request explicitly mentions preparing a welcome letter).

**Unresolved Alternatives:**
- **Referral award (x)** and **Anniversary benefit (y)** are not supported by any facts in this case. Their inclusion in the draft was incorrect (trajectory IDs: `x`, `y` in steps 3 and 4, rewarded but unrelated to facts).
- **Onboarding contact (b)** was not tested in this episode and remains unproven.

**Excluded Possibilities:**
- Sections not tied to the five facts (e.g., `x`, `y`) are ruled out unless explicitly required by policy (no evidence here).

**Observations:**
- The task failed due to missing required sections (`c`, `d`, `e`) and inclusion of irrelevant ones (`x`, `y`). The reward for `a` and `f` was valid, but incomplete selection caused failure (outcome: `task_success`: false).
