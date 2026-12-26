---
name: OD-od12-h03
description: |
  **Skill for Instance H03**
---

**Skill for Instance H03**  
When a customer is a **Member** (b) and placed the order via the **App** (c), the promotion applied is **Double points**. This overrides other conditions (e.g., subtotal ≥ CNY 200 and store-brand item) because the first true condition (b AND c) takes precedence.  

**Key Observations**  
- **Trajectory H03** confirms: b (Member) and c (App) are true → **Double points** is the correct label, not "Free shipping" (default).  
- **Unresolved Alternatives**: The structure of the three ordered conditions is not fully known, but the evidence rules out "Free shipping" as the default in this case.  

**Future Guidance**  
Prioritize checking if **b AND c** are true first; if so, apply **Double points**. Only default to "Free shipping" if none of the three conditions are met.
