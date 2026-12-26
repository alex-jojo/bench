---
name: multi-select-ol02-r16
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**  
1. **Sections `a` (Position & Start Date) and `b` (Contact Info)** are **always required**, regardless of attributes.  
2. **Section `c` (Training Session & Date)** is included when `cohort_training` is **true**.  
3. **Section `f` (Access Slot)** is included when `normally_remote` is **true**.  

**Applicability:**  
- The observed conditions (`cohort_training: true`, `normally_remote: true`) triggered the inclusion of sections `c` and `f`, alongside the always-required sections `a` and `b`.  
- Attributes like `support_requested` (true) and `cross_city_move` (false) did not influence section inclusion in this case.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Whether `support_requested: true` or `company_equipment: false` would require/exclude other sections (e.g., relocation details, equipment info).  
- **Ruled out:** Sections related to relocation (e.g., `relocation_contact`, `handover_method`) were not included, as `cross_city_move` was false.  

**Evidence:**  
- Trajectory `R16` (task_success: true) included sections `a`, `b`, `c`, and `f` under the observed flags.  
- No alternative section configurations were tested in this episode.  

**Note:** A single example cannot establish universal rules. Future cases must validate these inferences against differing attribute combinations.
