---
name: multi-select-ol01-r12
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Conditions (R12):**  
The successful draft included sections **a, b, c, d, e** with fields derived from the work order. Key flags in this case:  
- `cross_city_move: true`  
- `support_requested: true`  
- `company_equipment: true`  
- `cohort_training: true`  

**Evidence for Inclusion:**  
- **Section a (position, start_date):** Always required (no conditional flags tested here).  
- **Section b (contact details):** Always required (standard onboarding info).  
- **Section c (training session/date):** Required when `cohort_training: true`.  
- **Section d (handover method/date):** Required when `company_equipment: true` (equipment issuance necessitates handover logistics).  
- **Section e (relocation contact/deadline):** Required when **both** `cross_city_move: true` and `support_requested: true` (relocation support triggers this section).  

**Untested Possibilities:**  
- Whether `support_requested: true` alone (without `cross_city_move: true`) would still require section e.  
- Whether `company_equipment: false` would exclude section d (not tested here).  
- Whether `normally_remote: true` would exclude sections related to on-site logistics (not applicable in this case).  

**Unresolved Alternatives:**  
- The policy may allow section e to be included under other combinations of flags (e.g., `cross_city_move: true` alone).  
- The inclusion of sections a/b may depend on unstated conditions (e.g., role-specific requirements not tested here).  

**Conclusion:**  
Sections are included based on direct correlations between flags and fields (e.g., `cohort_training` → section c). However, single-episode evidence cannot confirm universal rules. Always verify against the reference sheet and policy for untested scenarios.
