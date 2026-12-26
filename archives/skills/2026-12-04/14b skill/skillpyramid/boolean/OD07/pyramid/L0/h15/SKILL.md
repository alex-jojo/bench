---
name: OD-od07-h15
description: |
  **Skill:**
---

**Skill:**  
If the customer is a *Member* (fact **b**), the promotion is **"Free shipping"**, regardless of other factors. This is supported by observation **H15**, where the only true fact was **b**, and the submitted label **"Free shipping"** was confirmed correct.  

**Unresolved alternatives:**  
Other conditions (e.g., involving **d**, **e**, or **f**) are untested in this case but could override **b** if they were true. However, **b** is the only applicable fact here, so **"Free shipping"** is the correct choice.  

**Instance-specific guidance:**  
Prioritize **fact b** (Membership status = "Member") as the sole trigger for **"Free shipping"** when no other conditions are met.
