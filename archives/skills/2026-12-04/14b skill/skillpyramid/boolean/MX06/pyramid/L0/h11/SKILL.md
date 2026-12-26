---
name: MX-mx06-h11
description: |
  **Skill:**
---

```markdown
**Skill:**  
When evaluating email priority, check for **b (customer's business affected)** and **c (no workaround)** first. If **b is true** and **c is false** (workaround exists), assign **P1**. Even if the sender requests urgency (**f**), this combination takes precedence over urgency-only triggers.  

**Observations from H11:**  
- **b** is true (customer's work blocked)  
- **c** is false (workaround exists)  
- **f** is true (urgent request)  
- **a** is false (no service failure)  
- **d** is false (no deadline)  
- **e** is false (non-executive sender)  

**Key Rule:**  
The presence of **b ∧ ¬c** (customer impact with workaround) triggers **P1**, overriding urgency requests (**f**) unless **a** (service failure) is also true.  

**Unresolved Alternatives:**  
- Could **f** alone justify P2? Not in this case, as **b ∧ ¬c** takes precedence.  
- Could **d** (deadline) influence priority? No deadline was stated here.  
```
