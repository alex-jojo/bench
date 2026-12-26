---
name: multi-select-ol12-r09
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Always include sections a (position/start date) and b (contact info)** – These were included in all successful episodes, regardless of flags.
- **Include section c (training details) if `cohort_training` is true** – Observed in this episode (cohort_training: true) and confirmed by correct inclusion of section c.
- **Include section e (relocation contact/deadline) if `support_requested` is true** – This episode had `support_requested: true`, and section e was included. No evidence yet rules out inclusion when `support_requested` is false.
- **Include section f (access slot) if `normally_remote` is true** – This episode had `normally_remote: true`, and section f was included. No evidence yet rules out inclusion when `normally_remote` is false.

**Excluded Possibilities:**
- **Section d (equipment-related)** is not included when `company_equipment` is false (as in this episode). No evidence yet confirms this is a rule, but the absence of equipment-related fields in the draft aligns with `company_equipment: false`.

**Unresolved Alternatives:**
- The role of `cross_city_move` in section inclusion is unclear. This episode had `cross_city_move: false`, but section e was included due to `support_requested: true`. Further data is needed to determine if `cross_city_move` independently affects section e or other sections.

**Cited Evidence:**
- Trajectory R09: Task success with sections a, b, c, e, f included based on flags (`cohort_training: true`, `support_requested: true`, `normally_remote: true`). No reward for unused sections, confirming strict adherence to inclusion rules.
