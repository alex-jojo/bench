---
name: multi-select-ol05-r09
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules (Established by R09):**
1. **Section `a` (Position & Start Date):** Always required. The draft includes this section regardless of attributes, as it contains foundational employee details (position, start_date).
2. **Section `b` (Contact Information):** Required when `contact_name` and `contact_email` are present in the reference. These fields were explicitly provided in the work order, triggering inclusion.
3. **Section `f` (Access Slot):** Required when `normally_remote` is **false**. In R09, `normally_remote: false` (employee works on-site), and the access slot was included. This aligns with the need for on-site access arrangements.

**Unresolved Alternatives:**
- **Other sections (e.g., training, relocation):** Not tested here. For example, `cohort_training: true` and `cross_city_move: true` were present, but sections related to training or relocation support (e.g., training details, relocation deadlines) were omitted. This does not rule out their inclusion under different attribute combinations.
- **Attribute interactions:** No evidence confirms whether sections depend on combinations of attributes (e.g., `cohort_training` + `company_equipment`). Single-case observations cannot establish such dependencies.

**Excluded Possibilities:**
- Sections not in the final draft (e.g., training details, relocation support) are **not required** in this specific case. However, this does not preclude their inclusion in other scenarios where attributes differ (e.g., if `support_requested: true` or `company_equipment: true`).

**Caveat:** A single episode cannot establish universal rules. These observations apply only to the conditions in R09.
