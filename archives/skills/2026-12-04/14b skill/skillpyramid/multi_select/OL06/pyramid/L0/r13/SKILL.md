---
name: multi-select-ol06-r13
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Supported Rules:**
1. **Company Equipment (section `c`)** is required when `company_equipment` is **true**.  
   - *Evidence:* In this episode, `company_equipment: true` but section `c` was not written, contributing to `task_success: false`.  
   - *Exclusion:* Not required when `company_equipment: false` (untested in this case).

2. **Remote Work Setup (section `e`)** is required when `normally_remote` is **true**.  
   - *Evidence:* `normally_remote: true` here, but section `e` was missing, leading to failure.  
   - *Exclusion:* Not required when `normally_remote: false` (untested).

3. **Training Details (section `f`)** is required when `training_session` and `training_date` are provided in the work order.  
   - *Evidence:* The reference included `training_session` and `training_date`, but section `f` was not written, contributing to failure.  
   - *Unresolved:* Unclear if these fields alone are sufficient or if `cohort_training: true` is also required (untested).

**Unresolved Alternatives:**
- Whether **relocation sections** (e.g., `g` for deadlines) are required when `cross_city_move: false` or `support_requested: false` (this case had both false, and no relocation sections were written, but failure may have been due to other missing sections).  
- Whether **referral code sections** (e.g., `h`) are conditionally required (untested here).

**Actionable Insight:**  
Include sections `c`, `e`, and `f` when their respective conditions are met (`company_equipment: true`, `normally_remote: true`, and `training_session`/`training_date` present). Avoid assuming other sections are unnecessary without explicit flag triggers.  

**Trajectory Reference:**  
- Episode `R13` failed due to missing sections `c`, `e`, and `f` despite correct inclusion of `a`, `b`, and `d`.  
- `task_success: false` confirms incomplete section coverage.
