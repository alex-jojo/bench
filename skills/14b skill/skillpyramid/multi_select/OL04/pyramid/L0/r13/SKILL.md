---
name: multi-select-ol04-r13
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Section `a` (Appointment)** is required for all new hires, as it was added and rewarded in this case.  
- **Section `e` (Relocation support)** is triggered when `cross_city_move` is true, even if `support_requested` is false (evidence: included despite no relocation request).  
- **Section `f` (Remote access)** is required regardless of `normally_remote` status (added here for an on-site worker).  
- **Sections `x` (Referral award)** and **`y` (Anniversary benefit)** are standard inclusions for all onboarding workflows, unrelated to specific employee facts.  

**Unresolved Alternatives:**  
- **Section `d` (Equipment handover)** was not tested here (company_equipment was true but `d` was not added). Its applicability depends on unobserved policy rules.  
- **Section `c` (Training schedule)** was not added despite `cohort_training` being false; no evidence confirms its exclusion.  

**Excluded Possibilities:**  
- **Section `b` (Onboarding contact)** was not required in this case, though its absence is not confirmed as a universal rule.  

**Caveat:** This instance does not establish *always* or *never* rules. For example, `e` may not apply if `cross_city_move` is false, and `d` may be required in other contexts. Always verify against additional cases.  

**Trajectory Evidence:**  
- Trajectory `R13` confirmed inclusion of `a`, `e`, `f`, `x`, `y` with task success.  
- No reward or exclusion was observed for `b`, `c`, or `d`.
