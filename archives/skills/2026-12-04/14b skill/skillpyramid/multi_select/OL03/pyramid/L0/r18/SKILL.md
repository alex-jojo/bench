---
name: multi-select-ol03-r18
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (from R18):**
1. **Always Required:**
   - **Section a** (`position`, `start_date`) — Mandatory for all onboarding letters.
   - **Section b** (`contact_name`, `contact_email`) — Always included for contact details.

2. **Conditional Inclusions:**
   - **Section c** (`training_session`, `training_date`) is required when `cohort_training` is **true** (confirmed in R18: `cohort_training: true`).
   - **Section d** (`handover_method`, `handover_date`) is required when `company_equipment` is **true** (confirmed in R18: `company_equipment: true`).
   - **Section e** (`relocation_contact`, `relocation_deadline`) is required when `support_requested` is **true** (confirmed in R18: `support_requested: true`).

**Unresolved Alternatives:**
- **Cross-city move (`cross_city_move`):** No evidence links this flag to any section inclusion. While `cross_city_move: false` in R18, the absence of a relocation section (e) in other scenarios (e.g., `cross_city_move: true` and `support_requested: false`) remains untested.
- **Remote work (`normally_remote`):** No observed effect on section inclusion in this case. Its interaction with other flags (e.g., `normally_remote: true` and `company_equipment: true`) is unresolved.

**Excluded Possibilities:**
- The evidence rules out sections being conditionally included based on `normally_remote` or `cross_city_move` in this instance. For example, `cross_city_move: false` did not prevent the inclusion of section e due to `support_requested: true`.

**Note:** A single example (R18) cannot establish universal rules. These inferences are provisional and require further validation across diverse flag combinations.
