---
name: multi-select-ol12-r16
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (from R16):**  
- **Section e (Relocation Details)** is required when `cross_city_move` is **true** and `support_requested` is **true**.  
  - Observed in R16: `cross_city_move=true`, `support_requested=true` → Section e included with `relocation_contact` and `relocation_deadline`.  
- **Section f (Access Slot)** is required when `normally_remote` is **true**.  
  - Observed in R16: `normally_remote=true` → Section f included with `access_slot`.  

**Excluded Possibilities (from R16):**  
- **Sections for cohort training** (e.g., training session/date) are **not required** when `cohort_training=false`.  
  - Observed in R16: `cohort_training=false` → No section for training details.  
- **Company equipment sections** are **not required** when `company_equipment=false`.  
  - Observed in R16: `company_equipment=false` → No equipment-related section.  

**Unresolved Alternatives:**  
- It is **unclear** whether `support_requested=true` alone (without `cross_city_move=true`) would trigger Section e.  
- It is **unclear** whether `normally_remote=true` could be satisfied by other sections (e.g., remote work policy details) instead of Section f.  
- No evidence yet links `referral_code` or `benefit_name` to any section inclusion.  

**Applicability:**  
These rules apply to the current instance but require further testing to confirm generalizability. A single example cannot establish "always" or "never" rules.
