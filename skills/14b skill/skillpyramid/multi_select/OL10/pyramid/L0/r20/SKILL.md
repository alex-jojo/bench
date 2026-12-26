---
name: multi-select-ol10-r20
description: |
  Provisional Skill for Onboarding Work Order Section Selection
---

### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules:**
1. **Relocation Support (Section e)** is required when `support_requested` is true (observed in this case, as the employee requested relocation support). The trajectory failed to include this section, leading to task failure.
2. **Training Schedule (Section c)** is required when `cohort_training` is true (observed here, as the employee attends cohort training). This was omitted in the trajectory.
3. **Remote Access (Section f)** is not required when `normally_remote` is false (employee works on-site), though it was included in the trajectory. This may be an incorrect addition unless other untested policy conditions apply.
4. **Referral Award (Section x)** has no direct fact linkage in this case (no mention of referrals in the request), suggesting its inclusion was speculative and not evidence-based.

**Unresolved Alternatives:**
- The policy allows for sections to depend on **one or two facts**, but the exact mappings are not explicitly stated. For example, `Appointment (a)` and `Onboarding contact (b)` were correctly added, but their necessity could depend on unstated rules.
- **Equipment Handover (d)** was not added, which aligns with `company_equipment` being false, but this is not confirmed as a rule (evidence rules it out as unnecessary here).

**Excluded Possibilities:**
- Sections like `Anniversary benefit (y)` are irrelevant here due to lack of facts about tenure or milestones.

**Cited Observations:**
- Trajectory IDs: `R20` (initial request and steps).
- Key omissions: Sections `c` (Training schedule) and `e` (Relocation support) were excluded, directly linked to the observed facts `cohort_training` and `support_requested`, respectively. Their absence caused task failure.
