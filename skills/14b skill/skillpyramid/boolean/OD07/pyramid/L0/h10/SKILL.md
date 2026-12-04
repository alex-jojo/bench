---
name: OD-od07-h10
description: |
  **Skill for Instance H10**
---

**Skill for Instance H10**  
When a customer has **no prior orders (a)** and is a **Member (b)**, the promotion **"Double points"** applies, **even if other conditions like weekend ordering (f)** are also true.  

**Evidence**:  
- Trajectory H10 shows **a = true**, **b = true**, and **f = true**.  
- The submitted label **"Free shipping"** was incorrect, confirming that the first true condition (**a AND b**) takes precedence over **f**.  
- The **default** (No promotion) is only used if all three conditions are false.  

**Unresolved Alternatives**:  
- The exact mapping of conditions to labels (e.g., whether "Double points" is tied to **a AND b**) is inferred from this case but requires further validation.  
- Other conditions (e.g., **c**, **d**, **e**) may still influence promotions in other scenarios.  

**Future Guidance**:  
Prioritize checking **a AND b** first for "Double points" in first-time Member orders, regardless of other factors like order day or channel.
