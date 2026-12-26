---
name: multi-select-ol12-r03
description: |
  Provisional Skill: Section Selection Based on Onboarding Facts
---

### Provisional Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
1. **Relocation Support (e)** is required when `support_requested` is true (observed in this case). The trajectory shows this section was untested (not added), but evidence rules out irrelevant sections like "y" (Anniversary benefit) and "x" (Referral award) as they are unrelated to relocation requests.
2. **Training Schedule (c)** is required when `cohort_training` is true (observed here). The draft in the example omitted this, contributing to task failure.
3. **Equipment Handover (d)** is required when `company_equipment` is true (observed here). This was also untested in the example.
4. **Remote Access (f)** may apply when `normally_remote` is true, but the policy requires independent verification; this remains unresolved as the example did not test it.

**Exclusions:**
- Sections like "a" (Appointment) and "b" (Onboarding contact) are not mandated by the given facts. The example added "a" (rewarded once) but this was unnecessary and did not contribute to success.

**Unresolved Alternatives:**
- The policy does not explicitly link `cross_city_move` (false here) to any section, so "b" (Onboarding contact) remains untested but not ruled out. However, its inclusion is not required by the observed facts.

**Cited Trajectory:**
- In `R03`, the draft included "a", "y", "x" but failed to add "c", "d", or "e", leading to `task_success: false`. The correct sections (c, d, e) were untested but required by the observed facts.
