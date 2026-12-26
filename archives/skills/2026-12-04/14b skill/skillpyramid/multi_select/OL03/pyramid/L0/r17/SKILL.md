---
name: multi-select-ol03-r17
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Company Equipment Section (e.g., "equipment"):** Required when `company_equipment` is **true** (observed in R17, where `company_equipment: true` but no equipment section was written, leading to task failure).
- **Relocation Details Section (e.g., "relocation"):** Required when `cross_city_move` is **true**, regardless of `support_requested` (R17 had `cross_city_move: true` but omitted relocation fields like `relocation_contact` and `relocation_deadline`).
- **Remote Work Setup Section (e.g., "remote"):** Required when `normally_remote` is **true** (R17 had `normally_remote: true` but no remote-specific fields were included).

**Applicability:**
- These rules apply to the current instance (R17) and align with the policy that section inclusion depends on work order flags. The failure in R17 stemmed from omitting sections tied to `company_equipment`, `cross_city_move`, and `normally_remote`.

**Unresolved Alternatives:**
- **Untested Possibility:** The catalog may require additional sections (e.g., "benefits" for `benefit_name`) or conditional logic (e.g., `support_requested: false` might exclude relocation support details but not the relocation section itself).
- **Evidence-Ruled-Out Case:** Sections unrelated to the five flags (e.g., "training" in R17) are not sufficient for success, as the draft in R17 included training details (section "c") but still failed due to missing critical sections.

**Citations:**
- R17: Task failure despite correct fields in sections a–d, but missing sections tied to `company_equipment`, `cross_city_move`, and `normally_remote`.
