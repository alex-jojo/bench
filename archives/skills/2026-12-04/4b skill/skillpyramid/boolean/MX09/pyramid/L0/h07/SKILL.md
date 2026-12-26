---
name: MX-mx09-h07
description: |
  The email's priority is determined by the conditions outlined in the shared task structure. The key facts are:
---

The email's priority is determined by the conditions outlined in the shared task structure. The key facts are:

- **b = true** (customer's business is affected, as their work is blocked).  
- **d = true** (deadline for delivery is explicitly stated).  
- **f = true** (sender explicitly asks for urgent action).  

**Condition Evaluation**:  
1. **Condition 1** (a OR e): False (service is running, sender is not executive).  
2. **Condition 2** (b): True (customer's business is affected). This is the first true condition, so the priority is determined by **b**, which maps to **P1**.  

**Skill Induction**:  
The email's priority is determined by **b** (customer's business affected) when it is true. This overrides other conditions like deadlines (d) or urgent requests (f) unless explicitly stated. However, in this case, **b** is the first true condition, so it takes precedence.  

**Unresolved Alternatives**:  
- If **d** (deadline) is true but **b** is false, the priority might shift to **P3**.  
- If **f** is true but **b** is false, the priority could be **P0** (urgent action).  

**Instance-Specific Guidance**:  
- **b** (customer's business affected) is the highest-priority condition when true.  
- **d** and **f** are secondary but only apply if **b** is false.  

**Skill**:  
If the email reports a customer's business being affected (**b = true**), the priority is **P1**. Otherwise, check for deadlines (**d**) or urgent requests (**f**), and default to **P3** if none apply.
