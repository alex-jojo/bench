---
name: multi-select-ol05-r07
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter includes sections based on the employee's attributes. Sections **a (position/start_date)**, **b (contact details)**, **d (handover)**, **e (relocation)**, and **f (access slot)** are required when the employee is moving cross-city (**cross_city_move = true**) and has requested relocation support (**support_requested = true**). Section **c (training)** is not included in this case, despite **cohort_training = true**, suggesting it is not required when **cross_city_move = true** and **normally_remote = false**.  

**Evidence for Inclusion:**  
- **Sections a, b, d, e, f** are included because:  
  - **cross_city_move = true** (handover, relocation, access slot).  
  - **support_requested = true** (relocation contact).  
  - **normally_remote = false** (access slot).  
- **Section c (training)** is not included, despite **cohort_training = true**, indicating it is not required in this scenario.  

**Evidence for Exclusion:**  
- **Section c** is excluded, even though **cohort_training = true**, suggesting the policy does not require training sections when **cross_city_move = true** and **normally_remote = false**.  

**Unresolved Alternative:**  
It remains untested whether **section c (training)** is required when **cohort_training = true** and **cross_city_move = true**. The current evidence only rules out its inclusion in this specific case, but other scenarios might require it.  

**Policy Implication:**  
The company’s fixed policy includes sections based on **cross_city_move** and **support_requested**, but **cohort_training** does not independently mandate a training section unless additional attributes (e.g., **normally_remote**) are met.
