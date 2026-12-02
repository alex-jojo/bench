---
name: OD-od01-h09
description: |
  **Skill for Instance H09**
---

**Skill for Instance H09**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H09 confirms `e` (store-brand item) and `f` (Saturday) are true.  
- The submitted label "No promotion" was incorrect because the third condition (e AND f) is satisfied, overriding the default.  

**Unresolved Alternatives:**  
- The first two conditions (e.g., a AND b, or c AND d) are untested in this case but could map to other promotions.  
- No evidence rules out other condition combinations (e.g., a OR b OR c) from being valid.  

**Future Guidance:** Prioritize checking for `e` and `f` first, as they directly trigger "Free shipping" when true.
