---
name: OD-od05-h04
description: |
  **Provisional Skill for Instance H04**
---

**Provisional Skill for Instance H04**  
If the order was placed on **Saturday (f)**, the promotion is **"Free shipping"**, even if other conditions like **(b AND c)** are also true. This overrides the **"Double points"** promotion that was incorrectly assumed.  

**Observations:**  
- **f (Saturday)** is true in this case.  
- The submitted **"Double points"** was incorrect, indicating that the first applicable condition is **f** (not **b AND c**).  
- **b (Member)** and **c (App)** are true but do not override the **f** condition.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether **f** is evaluated before **b AND c**) remains unspecified.  
- No evidence rules out that **f** might be a secondary condition in other cases.  

**Instance-Specific Guidance:**  
Prioritize **Saturday (f)** as the first condition in the evaluation sequence for this instance. Avoid assuming **"Double points"** applies when **f** is true.  

**Supporting Trajectory ID:** H04
