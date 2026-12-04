---
name: multi-select-ol12-r04
description: |
  Provisional Skill for Onboarding Letter Preparation
---

### Provisional Skill for Onboarding Letter Preparation

#### **Supported Rules**
1. **Section `a` (Position & Start Date)** is **always required**.  
   - *Evidence*: Included in all successful steps (e.g., `R04` step 1).  
   - *Observation*: Correct values from `work_order.reference.position` and `start_date` are mandatory.

2. **Section `b` (Contact Info)** is **always required**.  
   - *Evidence*: Included in all successful steps (e.g., `R04` step 2).  
   - *Observation*: Fields `contact_name` and `contact_email` are derived directly from `work_order.reference`.

3. **Section `c` (Training Details)** is **required if `cohort_training` is true**.  
   - *Evidence*: `R04` included it when `cohort_training: true`.  
   - *Observation*: Fields `training_session` and `training_date` are pulled from `work_order.reference`.

4. **Section `f` (Access Slot)** is **required if `normally_remote` is true**.  
   - *Evidence*: `R04` included it when `normally_remote: true`.  
   - *Observation*: Must use `work_order.reference.access_slot` (e.g., `2027-10-18 14:00 UTC`), not a future date like `2028-07-17`.

#### **Unresolved Alternatives**
- **Relocation Sections (e.g., `d` or `e`)**:  
  - *Untested Possibility*: May be required if `cross_city_move: true` (as in `R04`).  
  - *Evidence Rules Out*: No explicit exclusion in `R04`'s policy.  
  - *Note*: Missing in `R04`'s draft, which may have caused `task_success: false`.

- **Company Equipment Sections**:  
  - *Untested Possibility*: May be required if `company_equipment: true`.  
  - *Evidence Rules Out*: `R04` had `company_equipment: false`, but no explicit exclusion for this attribute.

#### **Key Takeaway**
A single episode cannot confirm *always* or *never* rules. For example, `section f` was included in `R04` due to `normally_remote: true`, but its field error (`2028-07-17` vs. `2027-10-18`) caused partial failure. Similarly, missing sections (e.g., relocation) may be required under `cross_city_move: true`, but this remains untested. Always verify field values against `work_order.reference` and ensure all policy-dependent sections are included.
