---
name: multi-select-ol01-r10
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include section e ("Relocation support")** when `support_requested` is true (observed in this case).  
- **Exclude section d ("Equipment handover")** when `company_equipment` is false (observed here).  
- **Exclude sections x ("Referral award") and y ("Anniversary benefit")** unless explicitly stated in the request (not mentioned here).  

**Observations:**  
- The trajectory added **section e** was not included, leading to task failure.  
- Sections **d, x, y** were added but are **not required** under the given facts (e.g., `company_equipment = false`, no referral/anniversary info).  

**Unresolved Alternatives:**  
- **Section a ("Appointment")** and **c ("Training schedule")** were rewarded but may not be universally required (e.g., `cohort_training = false` does not rule out other training).  
- **Section f ("Remote access")** was added but its relevance to `normally_remote = true` is untested (no reward given).  

**Evidence:**  
- Task failure in this episode (task_success: false) confirms **section e** was missing.  
- Sections **d, x, y** were added but **not rewarded**, indicating they are **excluded** under these conditions.  

**Conclusion:**  
Always include **e** when `support_requested = true`. Avoid **d, x, y** unless explicitly required. Test **a, c, f** against specific policy rules, as their applicability is unresolved here.  

**Cited Trajectory:** R10 (steps 1–6, outcome).
