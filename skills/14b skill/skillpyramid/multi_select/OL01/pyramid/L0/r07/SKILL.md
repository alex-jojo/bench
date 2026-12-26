---
name: multi-select-ol01-r07
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is true and `support_requested` is true, and `cohort_training` is true, the required sections are **a (Appointment)**, **c (Training schedule)**, **x (Referral award)**, and **y (Anniversary benefit)**.  

**Evidence:**  
- The trajectory (ID R07) shows that adding sections **a**, **c**, **x**, and **y** led to `task_success` (observation: `task_success`: true).  
- The facts `cross_city_move`: true, `support_requested`: true, and `cohort_training`: true were present in the initial request.  

**Unresolved Alternatives:**  
- Sections **x** and **y** (Referral award, Anniversary benefit) are not directly tied to the observed facts (e.g., no mention of referrals or anniversaries). These could represent untested policy rules or dependencies not captured by the provided facts.  
- Sections **e** (Relocation support) and **d** (Equipment handover) were not added, though `support_requested`: true and `company_equipment`: false might suggest **e** should be included. However, the evidence rules out **e** in this case since it was not part of the successful draft.  

**Applicability:**  
This rule applies to cases where an employee moves cities, requests relocation support, and attends cohort training. Alternative explanations (e.g., policy dependencies on other unmentioned factors) remain unresolved.
