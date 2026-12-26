---
name: multi-select-ol01-r07
description: |
  Provisional Skill: Section Inclusion Rules for Onboarding Letters
---

### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Observed Inclusions (Supported by Evidence):**  
- **Section `e` (Relocation Details)** is required when `cross_city_move` is **true** and `support_requested` is **true** (Trajectory R07).  
- **Section `c` (Training Details)** is required when `cohort_training` is **true** (Trajectory R07).  
- **Sections `a` (Position/Start Date), `b` (Contact Info), and `f` (Access Slot)** are included regardless of flags in this instance, suggesting they may be **always required**.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Section `d` (Equipment Issuance)** is not included when `company_equipment` is **false** (Trajectory R07).  

**Unresolved Alternatives (Need Further Testing):**  
- It is unclear if `normally_remote` being **true** affects the inclusion of sections related to remote work setup (e.g., a hypothetical section `g`).  
- The interaction between `normally_remote` and `cross_city_move` (both **true** in this case) may require additional rules for hybrid scenarios.  

**Policy Constraints:**  
- Sections are included based on at most two attributes. No contradictions observed in this case.  

**Caveat:**  
This skill is provisional. A single episode cannot confirm "always" or "never" rules. For example, `company_equipment` being **false** excludes equipment-related sections here, but further data is needed to generalize.
