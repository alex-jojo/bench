---
name: multi-select-ol11-r09
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Sections a (Position/Start Date)** and **b (Contact Name/Email)** are **always required** regardless of employee attributes.  
   - *Evidence:* Both sections were included in the successful draft (trajectory R09), and their fields matched the reference values. No alternative explanations exist for their exclusion.  

2. **Section d (Handover Method/Date)** is required when **cross_city_move is true** and **support_requested is true**.  
   - *Evidence:* In trajectory R09, `cross_city_move: true` and `support_requested: true` triggered section d. The handover details were correctly included.  

3. **Section e (Relocation Contact/Deadline)** is required when **cross_city_move is true** and **support_requested is true**.  
   - *Evidence:* Trajectory R09’s `cross_city_move: true` and `support_requested: true` directly correlate with section e’s inclusion.  

**Unresolved Alternatives:**  
- **Section c (Training Session/Date)**: The reference includes training details, but the draft omitted it. Since `cohort_training: false`, this might rule out a requirement for training sections. However, the policy allows for sections to depend on up to two attributes, and this case does not test that rule.  
- **Section f (Access Slot/Benefit Name)**: These fields were present in the reference but not included in the draft. No evidence confirms or denies their dependency on attributes like `normally_remote` or `company_equipment`.  

**Excluded Possibility:**  
- **Section c** is not required when `cohort_training: false`. This is supported by the absence of training-related sections in the successful draft.  

**Limitation:**  
A single example cannot establish universal rules. For instance, section d might also depend on `company_equipment: true`, but this is not tested here.
