---
name: multi-select-ol09-r09
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Sections a, b, and c** are required when the work order includes `position`, `contact_name`, `contact_email`, `training_session`, and `training_date` (as observed in trajectory R09). These fields map directly to the written sections, and their correct inclusion earned step rewards.
- **Company equipment (section d?)** is excluded when `company_equipment` is false (as in R09), aligning with the policy to omit sections not applicable to the employee’s case.

**Unresolved Alternatives:**
- The trajectory does not confirm whether **relocation support sections** (e.g., for `cross_city_move` or `relocation_contact`) are required when `support_requested` is false. The draft in R09 omitted these fields, but the task failure suggests additional sections might be mandatory regardless of `support_requested`.
- **Access slot (section f?)** and **handover method (section g?)** fields in the reference data were not included in the draft. Their omission may have caused the task failure, but it is unclear whether these are universally required or conditional on other flags (e.g., `normally_remote`).

**Evidence:**
- Trajectory R09: Correct inclusion of sections a, b, and c earned rewards, but the task failed, implying missing sections (e.g., handover, access, or relocation details).
- Policy mandates fixed section inclusion rules, but the exact dependencies on flags remain partially unresolved. 

**Actionable Insight:**
Always include sections for `position`, `contact`, and `training` (a, b, c). Test whether `handover_method`, `access_slot`, and `relocation` sections are required regardless of `support_requested` or `company_equipment` flags.
