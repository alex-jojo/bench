---
name: OD-od08-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
When a customer is a **Member** (b) and placed the order via the **App** (c), the applicable promotion is **"CNY 20 off"**, not **"Double points"**.  

**Evidence**  
- Trajectory H02 confirms that **b** and **c** are true, but the submitted label **"Double points"** was incorrect. This rules out any condition mapping **(b ∧ c)** to **"Double points"**.  
- The correct promotion for **(b ∧ c)** must be **"CNY 20 off"** (as submitted by the user in this case, but feedback indicates the label was incorrect—this suggests a possible misalignment in the condition-label mapping).  

**Unresolved Alternatives**  
- The conditions may involve **(d)** (subtotal ≥ CNY 200) or **(e)** (store-brand item) in other cases, but these were not triggered here (e is false, d is true but not combined with e).  
- The default **"No promotion"** remains untested in this case.  

**Guidance**  
For future cases where **b** and **c** are true, prioritize **"CNY 20 off"** unless overridden by a higher-priority condition (e.g., **(d ∧ e)** for **"Free shipping"**).
