---
name: multi-select-ol07-r11
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**  
1. **Section a (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R11).  
   - *Applicability:* Mandatory for all employees, regardless of attributes.  

2. **Section b (Contact Name & Email):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R11).  
   - *Applicability:* Mandatory for all employees, regardless of attributes.  

3. **Section c (Training Session & Date):** Required if `cohort_training` is true.  
   - *Evidence:* Included in trajectory R11 (cohort_training: true).  
   - *Applicability:* Triggers when `cohort_training` is true.  

4. **Section e (Relocation Contact & Deadline):** Required if both `cross_city_move` and `support_requested` are true.  
   - *Evidence:* Included in trajectory R11 (cross_city_move: true, support_requested: true).  
   - *Applicability:* Triggers only when both attributes are true.  

5. **Section f (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in trajectory R11 (normally_remote: true).  
   - *Applicability:* Triggers when `normally_remote` is true.  

**Unresolved Alternatives:**  
- **Section d (Equipment Details):** Not included in trajectory R11 (company_equipment: false). If `company_equipment` were true, this section might be required. However, the evidence does not confirm this rule.  
- **Section g (Benefit Name):** Not included in trajectory R11 (benefit_name: "book voucher" exists in reference but not in the final draft). The policy does not clarify whether benefits are conditional on attributes.  

**Excluded Possibilities:**  
- **Section d** is not required when `company_equipment` is false (trajectory R11).  
- **Section g** is not required in this case, but its inclusion depends on untested rules.  

**Citation:** Trajectory R11 (successful task_success) confirms inclusion of sections a, b, c, e, and f under the given attributes. Unneeded sections (e.g., d, g) are excluded based on observed outcomes.
