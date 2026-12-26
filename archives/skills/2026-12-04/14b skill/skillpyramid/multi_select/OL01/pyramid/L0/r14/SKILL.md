---
name: multi-select-ol01-r14
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Established Inclusions (Supported by R14):**  
- **Section `a` (position, start_date)** is included when the employee has a defined position and start date (always required? Possibly, as these are foundational details).  
- **Section `b` (contact_name, contact_email)** is included when `support_requested` is **true** (e.g., relocation support requested).  
- **Section `c` (training_session, training_date)** is included when `cohort_training` is **true**.  

**Excluded Possibilities (Ruled Out by R14):**  
- **Company equipment sections** (if any) are not included when `company_equipment` is **false**.  
- **Relocation-specific sections** (e.g., `relocation_contact`, `relocation_deadline`) are not included when `cross_city_move` is **false**, even though `support_requested` is **true** (suggests relocation support may not trigger those sections unless `cross_city_move` is true).  

**Unresolved Alternatives:**  
- **Section `a`** might be required regardless of flags (always required), but this cannot be confirmed with one example.  
- **Section `b`** might be tied to `support_requested` or `cross_city_move` (both true in R14), but no evidence distinguishes between them.  
- **Section `c`** is tied to `cohort_training`, but no data confirms it is never required when `cohort_training` is false.  

**Policy Implication:**  
The current episode supports conditional inclusion of sections based on flags, but further data is needed to confirm exclusions or universal rules. For example, `normally_remote` being false did not trigger any section in this case, but its role remains unresolved.  

**Trajectory Reference:**  
- R14: `task_success` = true, with sections `a`, `b`, `c` included based on flags `support_requested` (true), `cohort_training` (true), and foundational fields (position/start date).
