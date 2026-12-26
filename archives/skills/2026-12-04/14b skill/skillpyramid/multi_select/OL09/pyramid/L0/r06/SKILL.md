---
name: multi-select-ol09-r06
description: |
  Skill: Section Inclusion Based on Employee Attributes
---

### Skill: Section Inclusion Based on Employee Attributes

**Observed Rules:**
1. **Sections a, b, c, e, and f** are included when:
   - `cohort_training` is true (section c included for training details).
   - `cross_city_move` is true (section e included for relocation info).
   - `normally_remote` is true (section f included for access slot, possibly for remote onboarding).
   - `position` and `start_date` (section a) are always required.
   - `contact_name` and `contact_email` (section b) are always required.

2. **Section x (referral_code)** is **excluded** when:
   - `normally_remote` is true and `cross_city_move` is true, despite the presence of a `referral_code` in the reference data. This is supported by the 0 reward for section x in the trajectory, indicating it was incorrectly added.

**Unresolved Alternatives:**
- **Section f (access_slot)** may be required only when `normally_remote` is true, but this is not explicitly confirmed by the policy. The reward for this section was 1, suggesting it is valid here, but further testing is needed to confirm its dependency on `normally_remote`.

**Excluded Possibilities:**
- **Section x** is **not required** when `normally_remote` is true and `cross_city_move` is true. The trajectory explicitly rejects it, ruling out its inclusion under these conditions.

**Evidence:**
- Trajectory R06: Section x was added but earned 0 reward, confirming its exclusion. Sections a, b, c, e, and f were added with rewards of 1, indicating their correctness. The final task failure likely stems from the inclusion of section x, not missing sections.
