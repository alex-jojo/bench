---
name: multi-select-ol12-r12
description: |
  Provisional Skill for Onboarding Letter Preparation
---

### Provisional Skill for Onboarding Letter Preparation

#### Supported Rules:
1. **Sections a, b, d are always required** regardless of employee attributes.  
   - Evidence: These sections were included in the draft and earned rewards (observation `reward: 1`) in the trajectory. The task failure was unrelated to these sections, indicating they are mandatory.

2. **Section f is required when `company_equipment` is true**.  
   - Evidence: In this case, `company_equipment: true`, and section f was included. However, the field `access_slot` was incorrectly filled (`2028-07-17` instead of `2027-12-06` from the work order), causing the reward for that step to be `0`. This confirms the section is required but highlights the need for accurate data entry.

3. **Section c (relocation details) is likely required when `cross_city_move` is true**.  
   - Evidence: The work order has `cross_city_move: true`, but the draft omitted section c (which would include `relocation_contact` and `relocation_deadline` from the reference). This omission likely caused the overall task failure (`task_success: false`), as the letter was incomplete.

#### Unresolved Alternatives:
- **Section e or other sections**: The trajectory does not clarify whether additional sections (e.g., for `support_requested` or `normally_remote`) are required. These attributes were not tested in this instance.
- **Section f's field dependency**: While `company_equipment: true` triggers section f, the policy does not specify whether other attributes (e.g., `cohort_training`) influence its inclusion. This remains unresolved.

#### Key Takeaway:
Include sections a, b, d unconditionally, and add section f if `company_equipment` is true. For `cross_city_move: true`, ensure a section (likely c) with relocation details is included. Verify all field values against the work order to avoid errors.
