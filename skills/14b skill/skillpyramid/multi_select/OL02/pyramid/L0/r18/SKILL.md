---
name: multi-select-ol02-r18
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e)** is required when `support_requested` is true (observed in this case). The employee explicitly requested relocation support, so section **e** must be included.
- **Training Schedule (c)** is required when `cohort_training` is true (observed here). The employee will attend cohort training, so section **c** must be included.
- **Equipment Handover (d)** is excluded when `company_equipment` is false (as in this case). No equipment is issued, so **d** is not needed.
- **Remote Access (f)** may be required when `normally_remote` is true (observed here), but this case shows it was added without reward, suggesting it might not be mandatory under the policy. However, this remains unresolved due to insufficient evidence.

**Unresolved Alternatives:**
- **Onboarding Contact (b)** and **Appointment (a)** were added in the trajectory but not rewarded. Their applicability is unclear without explicit policy linkage to the observed facts.
- **Referral Award (x)** and **Anniversary Benefit (y)** were added but lack any supporting evidence in the request, indicating they are likely unneeded.

**Excluded Possibilities:**
- **Equipment Handover (d)** is explicitly ruled out by `company_equipment = false`.

**Trajectory Citations:**
- The failure (`task_success = false`) confirms missing required sections (e.g., **e**, **c**) and inclusion of unneeded ones (e.g., **x**, **y**).
- The reward for **a** (Appointment) was 1, but the final outcome shows it was not part of the correct solution, suggesting it is not universally required.
