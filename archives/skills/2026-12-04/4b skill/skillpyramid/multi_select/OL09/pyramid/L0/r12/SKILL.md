---
name: multi-select-ol09-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter includes sections **a**, **b**, **d**, and **f** when the employee is **normally remote** (true), **not moving cross-city** (false), and **no relocation support requested** (false). These sections are required based on the employee’s attributes, as evidenced by the successful draft.  

**Supported Rules:**  
- **Section a** (position, start date) is always required, regardless of attributes.  
- **Section b** (contact info) is required for all employees.  
- **Section d** (handover method/date) is included because the employee is not moving cross-city (cross_city_move: false), and the handover method is specified in the reference.  
- **Section f** (access slot) is included because the employee is normally remote (normally_remote: true), aligning with the access slot’s relevance to remote onboarding.  

**Evidence Rules Out:**  
- **Section e** (relocation-related) is excluded because **cross_city_move** is false and **support_requested** is false, making relocation irrelevant.  
- **Section g** (benefits) is not included, though the reference contains a benefit name, as the policy does not mandate benefits for normally remote employees.  

**Unresolved Alternatives:**  
- Whether **section e** might be required if **support_requested** were true (even if **cross_city_move** is false).  
- Whether **section g** could be required for employees with benefits (e.g., book vouchers), though the policy does not explicitly tie benefits to attributes.  

**Citation:**  
Trajectory ID: R12, Observation 1: Section a added with correct fields. Observation 2: Section b added. Observation 3: Section d added. Observation 4: Section f added. Final draft includes these sections with correct values.
