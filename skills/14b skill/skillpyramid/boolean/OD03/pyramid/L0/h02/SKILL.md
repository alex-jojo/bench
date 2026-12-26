---
name: OD-od03-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
If the customer is a **Member** (b) **and** the order was placed on **Saturday/Sunday** (f), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H02 confirms that **b (Member)** and **f (Saturday)** being true triggers **"Free shipping"**.  
- Other facts (a, c, d, e) are false here, so they do not override this condition.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm if **"Free shipping"** is the only promotion for this condition or if other combinations (e.g., **d + e**) might also trigger it.  
- The order channel (**Website**, not app) and low subtotal (**< CNY 200**) are not relevant here but could matter in other cases.  

**Instance-Specific Guidance:**  
Prioritize **b AND f** as the first condition to check for **"Free shipping"**. If false, evaluate subsequent conditions using the remaining facts.
