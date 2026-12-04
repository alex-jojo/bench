---
name: multi-select-ol11-r17
description: |
  Provisional Skill: Section Inclusion Based on Cross-City Move
---

### Provisional Skill: Section Inclusion Based on Cross-City Move

**Observations from Trajectory R17:**
- **Section e** (relocation contact and deadline) was included when `cross_city_move` was **true**.
- **Section a** (position and start date), **b** (contact details), and **f** (access slot) were included regardless of attribute values, likely due to mandatory fields in the work order.

**Supported Rules:**
- **Section e** is required **if** `cross_city_move` is **true**.  
  *Evidence:* In R17, `cross_city_move: true` triggered inclusion of section e with `relocation_contact` and `relocation_deadline`.

**Unresolved Alternatives:**
- **Section f** (access slot) was included despite `normally_remote: true`. It is unclear whether this is always required or contingent on other attributes (e.g., `cross_city_move` or `company_equipment`).  
- **Section b** (contact details) was included even though `support_requested: false`. No evidence rules out its dependency on `support_requested`.

**Excluded Possibilities:**
- **Sections for training** (e.g., training session/date) were omitted when `cohort_training: false`. This aligns with the policy that such sections are conditionally required based on `cohort_training`.  
- **Sections for company equipment** (e.g., handover method/date) were excluded when `company_equipment: false`, consistent with the policy.

**Conclusion:**  
Section e is reliably tied to `cross_city_move: true`. Other sections require further testing to confirm their dependency on attributes like `normally_remote` or `support_requested`.
