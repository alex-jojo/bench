---
name: multi-select-ol04-r03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `support_requested` is **true**, sections **b** (contact details) and **e** (relocation details) are **required**. Section **a** (position and start date) is **always required** regardless of flags. Section **d** (equipment) is required when `company_equipment` is **true**.  

**Observations from Trajectory R03:**  
- **Inclusion of Section b (contact details):**  
  - `support_requested` was **true**. Section b was included, and its first write earned a reward (observed in step 2).  
- **Inclusion of Section e (relocation details):**  
  - `support_requested` was **true** (even though `cross_city_move` was **false**). Section e was included, and its first write earned a reward (observed in step 3).  
- **Inclusion of Section a (position/start date):**  
  - Section a was written twice (steps 1 and 4). The first write earned a reward (step 1), but the duplicate did not. This indicates that **duplicate sections are invalid** and must be avoided.  
- **Exclusion of Section d (equipment):**  
  - `company_equipment` was **true**, but no write for section d occurred. This likely caused the task to fail, as the final draft was incomplete (missing required sections).  

**Untested Possibilities:**  
- Whether `normally_remote` or `cohort_training` affect section inclusion (not tested in this case).  
- Whether section d (equipment) is required only when `company_equipment` is **true** (not confirmed by this trajectory).  

**Evidence Rules Out:**  
- Section e is **not** conditionally excluded by `cross_city_move` being **false** (it was included despite this).  
- Duplicates of any section (e.g., section a) are invalid and prevent success.  

**Unresolved Cases:**  
- Whether other sections (e.g., training or handover sections) are required based on other flags (e.g., `training_session` or `handover_method`).  
- Whether `normally_remote` affects the inclusion of remote-work-related sections (not tested here).  

**Actionable Rule:**  
Always include sections **a**, **b**, and **e** when `support_requested` is **true**, and include section **d** when `company_equipment` is **true**. Avoid duplicates.
