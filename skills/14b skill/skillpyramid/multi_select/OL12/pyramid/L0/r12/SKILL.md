---
name: multi-select-ol12-r12
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Section "a" (Appointment)** is required when onboarding a new employee, as indicated by the initial request for a welcome letter. This is always applicable.
- **Section "b" (Onboarding contact)** is required for all new hires, as it establishes communication channels. This is always applicable.
- **Section "d" (Equipment handover)** is required when `company_equipment` is true (equipment is issued), as observed in the initial request.
- **Section "c" (Training schedule)** is required when `cohort_training` is true (employee attends training), which was explicitly stated in the request but **not added** in the trajectory, leading to task failure.
- **Section "e" (Relocation support)** is **excluded** because `support_requested` is false (employee did not request support), even though `cross_city_move` is true. The evidence rules out its inclusion here.

**Unresolved Alternatives:**
- **Section "f" (Remote access)** and **"x" (Referral award)**, **"y" (Anniversary benefit)** were added in the trajectory but are **not supported** by the given facts. Their inclusion is untested and likely incorrect under the policy.
- **Section "c" (Training schedule)** was omitted in the trajectory, which directly caused task failure. This highlights a critical gap in applying the policy.

**Citations:**
- Trajectory IDs: `R12` (initial request), steps 1–7 (actions and rewards).
- Observations: `cohort_training = true` (requires "c"), `support_requested = false` (excludes "e"), `company_equipment = true` (requires "d").
