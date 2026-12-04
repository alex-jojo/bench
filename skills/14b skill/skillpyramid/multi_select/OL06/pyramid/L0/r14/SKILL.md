---
name: multi-select-ol06-r14
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Section a** (Position & Start Date) is **always required**.  
  *Evidence:* Included in all successful steps (R14: step 1, reward=1).  
- **Section b** (Contact Info) is **always required**.  
  *Evidence:* Included in all successful steps (R14: step 2, reward=1).  
- **Section c** (Training Session & Date) is **required if `cohort_training` is true**.  
  *Evidence:* Included in R14 (cohort_training=true, reward=1).  
- **Section f** (Access Slot) is **required if `normally_remote` is true**.  
  *Evidence:* Included in R14 (normally_remote=true, reward=1).  

**Excluded Cases:**  
- **Section e** (Relocation Contact & Deadline) is **not required when `cross_city_move` is false**.  
  *Evidence:* R14 included section e despite `cross_city_move=false`, but this was not rewarded (step 4, reward=1 for other sections, but task failed). The task failure suggests section e was unneeded here.  
- **Section x** (Referral Code) is **not required in this context**.  
  *Evidence:* R14 included section x (step 6, reward=0), indicating it was unnecessary.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. For example, `support_requested` (true in R14) might trigger sections unrelated to relocation, but no such section was tested here.  
- **Section d** (Benefit Name) was in the reference but not written in R14. Its inclusion depends on unstated conditions (e.g., `company_equipment` or `benefit_name` presence).  

**Actionable Rule:**  
Include sections **a, b, c, and f** when their conditions are met (`cohort_training=true`, `normally_remote=true`). Exclude **e** if `cross_city_move=false` and **x** if no explicit policy requires it. Verify against the work order’s flags and reference data for each case.  

*Cite:* R14 (task_success=false, sections a/b/c/f rewarded, e/x unrewarded).
