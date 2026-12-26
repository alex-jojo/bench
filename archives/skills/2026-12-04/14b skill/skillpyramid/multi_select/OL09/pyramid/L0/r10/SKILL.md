---
name: multi-select-ol09-r10
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules:**
- **Sections a and b** are included in all cases observed (trajectory R10). These sections contain **position/start_date** (a) and **contact details** (b), which are likely **always required** regardless of attributes.
- **Section d** (handover method/date) is included when **company_equipment is true** (trajectory R10: `company_equipment: true`). This suggests a potential rule: *section d is required if company_equipment is true*.
- **Section e** (relocation contact/deadline) is included when **cross_city_move is true** (trajectory R10: `cross_city_move: true`). This suggests a potential rule: *section e is required if cross_city_move is true*.

**Unresolved Alternatives:**
- **Other attributes** (e.g., `support_requested`, `normally_remote`, `cohort_training`) are **not tested** in this case. For example:
  - `support_requested: false` in trajectory R10, but **no section** explicitly addresses relocation support requests. It is unclear if `support_requested` affects section inclusion.
  - `normally_remote: false` and `cohort_training: false` in trajectory R10, but their relationship to any section is **untested**.
- **Section d** might also be required regardless of `company_equipment` (e.g., always included), but this is **not confirmed** by this single example.
- **Section e** might depend on both `cross_city_move` **and** `support_requested`, but the latter is false here, so this interaction remains **unresolved**.

**Evidence Summary:**
- **Confirmed:** Sections a and b are included in trajectory R10. Sections d and e align with `company_equipment: true` and `cross_city_move: true`, respectively.
- **Unconfirmed:** No evidence rules out other dependencies (e.g., `support_requested` or `normally_remote`) or alternative triggers for sections d and e.
- **Limitation:** A single example cannot establish *always* or *never* rules. For instance, sections d and e may be required under other conditions not tested here.
