---
name: multi-select-ol07-r01
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Equipment handover (d)** is required when `company_equipment` is true (evidence: added in step 3, reward=1).
- **Remote access (f)** is required when `normally_remote` is true (evidence: added in step 5, reward=1).
- **Relocation support (e)** is excluded when `support_requested` is false (evidence: added in step 4, but task failure suggests this was incorrect).
- **Training schedule (c)** is likely required when `cohort_training` is true (not tested in this trajectory; unresolved alternative).
- **Referral award (x)** and **Anniversary benefit (y)** are unrelated to the provided facts (evidence: added in steps 6–7, but task failure implies they were unneeded).

**Unresolved Alternatives:**
- Whether **Appointment (a)** and **Onboarding contact (b)** are mandatory (added in steps 1–2, but their necessity is untested in this case).
- Whether **Training schedule (c)** is required for `cohort_training` (not tested here, though logically plausible).

**Excluded Possibilities:**
- **Relocation support (e)** is not required when `support_requested` is false (evidence: task failure after including it).

**Observations:**
- The trajectory incorrectly included `e`, `x`, and `y`, which were not justified by the facts. The correct selection likely includes `d`, `f`, and possibly `c`.
