---
name: multi-select-ol06-r07
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Observed Inclusions (from trajectory R07):**  
- **Sections `a` and `b`** are always included, as they contain core onboarding details (`position`, `start_date`, `contact_name`, `contact_email`).  
- **Section `d`** (handover method/date) is included when `company_equipment` is **true** (equipment issued).  
- **Section `e`** (relocation contact/deadline) is included when both `cross_city_move` is **true** and `support_requested` is **true**.  

**Evidence:**  
- In R07, `company_equipment: true` triggered section `d` (`handover_method: "desk pickup"`).  
- `cross_city_move: true` and `support_requested: true` triggered section `e` (`relocation_contact`, `relocation_deadline`).  
- Sections `a` and `b` were included regardless of flags, suggesting they are mandatory.  

**Unresolved Alternatives:**  
- No evidence rules out other attribute combinations (e.g., `normally_remote` or `cohort_training`) influencing section inclusion.  
- A single example cannot confirm if `section d` is **only** triggered by `company_equipment` or if other factors (e.g., `cross_city_move`) might also play a role.  

**Untested Possibilities:**  
- Whether `section e` is required if `support_requested` is **false** but `cross_city_move` is **true** (e.g., no relocation support requested).  
- Whether `section d` is required if `company_equipment` is **false** but `normally_remote` is **true** (e.g., remote work without equipment).  

**Conclusion:**  
The observed conditions support conditional inclusions for sections `d` and `e`, but further data is needed to confirm exclusions or alternative triggers.
