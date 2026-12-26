---
name: multi-select-ol04-r04
description: |
  Provisional Skill: Section Inclusion Based on `normally_remote` and Field Accuracy
---

### Provisional Skill: Section Inclusion Based on `normally_remote` and Field Accuracy

**Observations from Trajectory R04:**
- Sections **a, b, d, e** were correctly included with accurate fields (position, contact details, handover info, relocation details).
- Section **f** (access slot) was included but **incorrectly** used `"2028-07-17 14:00 UTC"` instead of the reference value `"2027-09-06 14:00 UTC"`, leading to task failure.
- The employee’s `normally_remote` flag was **true**, which likely triggered the inclusion of section **f** (access slot details).

**Inclusion Rules:**
- **Section f is required when `normally_remote` is true** (evidenced by its inclusion in this case and the presence of `access_slot` in the reference data).
- **Other sections (a, b, d, e)** are required regardless of flags (e.g., position, contact info, handover, relocation details).

**Unresolved Alternatives:**
- **Untested possibility:** Section **f** might also depend on other flags (e.g., `company_equipment` or `cross_city_move`), but this case does not confirm or rule it out.
- **Evidence rules out:** Section **f** is not conditionally excluded by `cohort_training` (false) or `support_requested` (true), as it was included here.

**Field Accuracy:**
- The assistant must **copy `access_slot` directly from the reference** (not infer or modify dates). The error in R04 was a date mismatch, not a logic flaw in inclusion.

**Conclusion:**
- Include **section f** when `normally_remote` is true, and **strictly use the `access_slot` value from the reference**. Other sections (a, b, d, e) are always required. A single error in field values (e.g., date) invalidates the task, even if all required sections are present.
