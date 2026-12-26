---
name: multi-select-ol02-r04
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (Trajectory R04):**
- **Sections a, b, c, d, f** are included when:
  - **Section a** (position, start_date): Always required (observed in all steps).
  - **Section b** (contact details): Always required (observed in all steps).
  - **Section c** (training session, date): Included when `cohort_training` is **true** (observed here, as `cohort_training: true`).
  - **Section d** (handover method, date): Always required (observed in all steps).
  - **Section f** (access slot): Included when `normally_remote` is **true** (observed here, as `normally_remote: true`).

**Excluded or Unresolved Cases:**
- **Company equipment** (`company_equipment: true`): No section in the draft corresponds to this flag. The catalog may lack a section for equipment issuance, or it may be handled outside this task.
- **Relocation support** (`cross_city_move: false`, `support_requested: false`): No sections for relocation are included, consistent with both flags being false. However, this does not rule out the need for a section if either flag were true in another case.
- **Untested possibilities**: Whether sections for `company_equipment` or `support_requested` exist in the catalog but were omitted due to policy (e.g., only included when specific conditions are met).

**Alternative Explanations:**
- The absence of a section for `company_equipment` could reflect a catalog omission or a policy to omit it unless explicitly required by another rule (e.g., if `company_equipment: true` always triggers a section, but this case does not test that).
- The inclusion of section f (`access_slot`) when `normally_remote: true` may be specific to this policy, but further data is needed to confirm if this is a general rule.

**Conclusion:**  
Include sections a, b, c, d, and f under the observed conditions. Exclude sections for `company_equipment` and `relocation` when their flags are false. Reserve judgment on untested scenarios (e.g., `company_equipment: true` triggering a section).
