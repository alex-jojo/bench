---
name: MX-mx08-h18
description: |
  Provisional Skill for Priority Assignment
---

### Provisional Skill for Priority Assignment

**Observations:**  
When **b (customer business affected)** and **c (no workaround)** are both true, the priority is **P1**, even if **a (service failure)** is false, **d (deadline)** is false, **e (executive sender)** is false, and **f (urgent request)** is false. This overrides the default of **P3**.

**Evidence from Trajectory H18:**  
- **b = true** (customer work blocked)  
- **c = true** (no workaround)  
- **a = false** (service normal)  
- **d = false** (no deadline)  
- **e = false** (non-executive sender)  
- **f = false** (usual schedule requested)  

**Unresolved Alternatives:**  
- It is unclear whether **b AND c** alone is sufficient for **P1** (as opposed to requiring **a** or **d**).  
- The exact mapping of conditions to priorities (e.g., whether **b AND c** maps to **P1** or **P2**) is not fully specified in the task definition.  

**Instance-Specific Guidance:**  
If **b AND c** are true, assign **P1**. Otherwise, evaluate subsequent conditions or default to **P3**.
