---
name: multi-select-ol11-r03
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules**  
- **Always Include**:  
  - `a` (Appointment) and `b` (Onboarding contact) are required for all onboarding tasks, as evidenced by their inclusion in the draft and reward (steps 1–2).  
  - `c` (Training schedule) is required when `cohort_training` is true (explicitly stated in the request). The draft omitted this, leading to task failure.  
  - `f` (Remote access) is required when `normally_remote` is true (employee works remotely).  

- **Never Include**:  
  - `d` (Equipment handover) is excluded when `company_equipment` is false (no equipment issued).  
  - `e` (Relocation support) is excluded when `support_requested` is false (no relocation support requested), despite its inclusion in the draft (step 3).  

**Unresolved Alternatives**  
- `x` (Referral award) and `y` (Anniversary benefit) were added (steps 5–6) but lack direct evidence from the request. Their inclusion is untested and likely incorrect.  

**Observations**  
- Task failure (`task_success: false`) confirms missing `c` and extraneous sections (`e`, `x`, `y`).  
- Reward for `a` and `b` (steps 1–2) validates their necessity.  

**Cited Trajectory**  
- `R03`: Steps 1–6 show inclusion/exclusion decisions and final submission failure.  

**Applicability**  
- Future tasks must prioritize `a`, `b`, `c`, and `f` under the given facts. Avoid `d` and `e` when their conditions are false. Do not assume `x`/`y` unless explicitly requested.
