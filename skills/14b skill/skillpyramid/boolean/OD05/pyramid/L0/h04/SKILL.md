---
name: OD-od05-h04
description: |
  **Skill for Instance H04**
---

**Skill for Instance H04**  
If the order was placed on **Saturday or Sunday (f = true)**, the promotion is **"Free shipping"**, regardless of membership status (b) or app usage (c). This overrides any earlier conditions (e.g., "Double points" from b AND c).  

**Evidence**:  
- Trajectory H04: `order_day = Saturday` (f = true) triggered **Condition 3** (`e OR f`), leading to **"Free shipping"**, not "Double points".  
- The submitted "Double points" was incorrect because **Condition 1** (a = false) and **Condition 2** (d = false) were false, but **Condition 3** was true.  

**Unresolved Alternatives**:  
- The exact mapping of facts to conditions (e.g., whether Condition 2 uses `b AND c AND d` or another combination) remains untested.  
- Future cases must prioritize checking **f (weekend)** and **e (store-brand item)** first, as they may override other promotions.  

**Instance-Specific Guidance**:  
- When `f = true`, select **"Free shipping"** unless a higher-priority condition (not tested here) applies.  
- Avoid assuming "Double points" from b AND c if `f` is true.
