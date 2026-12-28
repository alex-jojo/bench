---
name: multi-select-ol11-r01
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory demonstrates that sections **a (Appointment)**, **b (Onboarding contact)**, and **e (Relocation support)** are required based on the employee’s needs. The evidence confirms:  
- **cohort_training is false** (employee does not attend training), so **c (Training schedule)** is untested and excluded.  
- **support_requested is true** (relocation support requested), so **e (Relocation support)** is required, but **x (Referral award)** is untested and irrelevant.  
- **cross_city_move is true** and **normally_remote is true**, which align with **a** and **b** but not **x**.  

**Rules supported:**  
- **a** and **b** apply universally for onboarding.  
- **e** is required when **support_requested** is true.  
- **c** and **x** are untested and excluded due to conflicting facts (no training, no referral link).  

**Unresolved alternatives:**  
- **d (Equipment handover)** is untested but may apply if **company_equipment** were true (it is false).  
- **f (Remote access)** is untested and unrelated to the employee’s stated needs.  

**Conclusion:** The draft missing **e** and including **c/x** fails the task. The correct sections are **a, b, e**.
