---
name: multi-select-ol02-r20
description: |
  Provisional Skill for Onboarding Letter Preparation
---

### Provisional Skill for Onboarding Letter Preparation

**Rule 1: Section Inclusion Based on Flags**  
- **Training Section (c)** is included when `cohort_training` is **true** (e.g., `T27` included section c with training details).  
- **Handover Section (d)** is included when `company_equipment` is **true** (e.g., `T27` included section d for equipment handover).  
- **Relocation Support Sections** are excluded when `cross_city_move` is **false**, even if `support_requested` is **true** (e.g., `T27` omitted relocation-specific sections despite `support_requested: true`).  
- **Remote Work Sections** are not explicitly triggered by `normally_remote: true` in this case (e.g., `T27` did not include a remote work section).  

**Rule 2: Field Accuracy from Reference Data**  
- **Mandatory fields** (e.g., `access_slot` in section f) must be copied **exactly** from the work order’s reference data. In `T27`, an incorrect `access_slot` value (`2028-07-17`) caused a failed submission, despite correct section inclusion.  

**Unresolved Alternatives**  
- **Section f** (access slot) may be required only if `normally_remote: true` or `cohort_training: true` (both true in `T27`), but its inclusion is not explicitly tied to these flags in the policy.  
- **Remote work sections** may be conditionally required based on `normally_remote`, but this was not validated in `T27`.  

**Evidence**  
- `T27` successfully included sections a, b, c, d (rewarded steps) but failed due to an incorrect `access_slot` in section f.  
- `cross_city_move: false` excluded relocation-related sections, despite `support_requested: true`.  

**Conclusion**  
Sections are included based on flag combinations, but field accuracy is non-negotiable. Always verify field values against the reference data, and test edge cases (e.g., `normally_remote` with/without remote-specific sections).
