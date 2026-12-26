---
name: multi-select-ol11-r01
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section 'a' (Position & Start Date)** is always required.  
   - *Evidence:* Included in all successful attempts (trajectory R01).  
   - *Applicability:* Mandatory for all employees, regardless of attributes.  

2. **Section 'b' (Contact Info)** is always required.  
   - *Evidence:* Included in all successful attempts (trajectory R01).  
   - *Applicability:* Mandatory for all employees, regardless of attributes.  

3. **Section 'e' (Relocation Details)** is required if `cross_city_move` or `support_requested` is true.  
   - *Evidence:* Trajectory R01 includes section 'e' when `cross_city_move` and `support_requested` are both true.  
   - *Applicability:* Applies to cases where relocation is involved.  

**Unresolved Alternatives:**  
- **Section 'd' (Access Slot)** may be required if `normally_remote` is true.  
  - *Evidence:* Trajectory R01 includes `normally_remote` as true but omits section 'd', leading to task failure.  
  - *Untested Possibility:* Section 'd' might depend on `normally_remote` being true.  
  - *Ruled Out:* Section 'd' is not explicitly tied to `company_equipment` or `cohort_training` (both false in R01).  

**Excluded Possibility:**  
- **Section 'c' (Training Details)** is not required when `cohort_training` is false.  
  - *Evidence:* Trajectory R01 skips section 'c' despite `training_session` and `training_date` in the reference.  
  - *Rule:* Section 'c' is only required if `cohort_training` is true.  

**Key Limitation:**  
A single example (R01) cannot confirm or deny rules for sections not included. For instance, section 'd'’s dependency on `normally_remote` remains unresolved.  

**Citation:** Trajectory R01 (steps 1–3, final draft).
