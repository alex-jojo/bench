---
name: multi-select-ol09-r13
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
1. **Relocation Sections (e.g., "e")** are included when `cross_city_move` is **true** and `support_requested` is **true** (observed in R13: both flags true, section e written).
2. **Handover Sections (e.g., "d")** are included when `handover_method` and `handover_date` are provided in the reference (observed in R13: section d written with these fields).
3. **Contact Information (e.g., "b")** is always required, as it was included in R13 despite no explicit flag dependency.

**Unresolved Alternatives:**
- **Company Equipment (flag `company_equipment`: true in R13)**: No section was written for equipment issuance. The evidence neither confirms nor rules out a required section for this flag.
- **Training Details (flag `cohort_training`: false in R13)**: No training section was written, but this may be optional when `cohort_training` is false. Unconfirmed if a training section is ever required.
- **Benefits Section**: The reference includes `benefit_name`, but no section was written. Unclear if this is conditionally required (e.g., when `normally_remote` is true).

**Excluded Possibilities:**
- **Duplicate Sections**: The draft in R13 had no duplicates, and the task failed due to missing sections, not excess ones. Thus, duplication is not a rule here.

**Caveat:** A single episode (R13) cannot establish universal rules. For example, while section e was included for relocation support, other episodes may vary in flag combinations and required sections.
