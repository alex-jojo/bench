---
name: OD-od03-h14
description: |
  **Skill for Instance H14**
---

**Skill for Instance H14**  
If the customer has zero prior orders (`a = true`) **AND** the order includes a store-brand item (`e = true`), apply **"Double points"**.  

**Observations**:  
- `a` (prior orders = 0) and `e` (store-brand item) are both **true** in this case.  
- The submitted label **"No promotion"** was incorrect, confirming that the first condition (involving `a` and `e`) applies.  
- Other facts (`b`, `c`, `d`, `f`) are **false**, so they do not override this condition.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is unknown, but this instance confirms that `a` and `e` together trigger a promotion.  
- Other conditions (e.g., involving `d` or `f`) remain untested here.  

**Future Guidance**:  
Prioritize checking for combinations of `a` and `e` in future cases. If both are true, apply **"Double points"** unless a higher-priority condition explicitly overrides it.
