---
name: OD-od12-h02
description: |
  **Skill:**
---

**Skill:**  
When a customer is a **Member** (b) **and** placed the order through the **App** (c), the promotion applied is **"CNY 20 off"**. This is supported by trajectory **H02**, where these two facts were true, and the correct label was "CNY 20 off".  

**Unresolved Alternatives:**  
- The conditions for "Double points" or "Free shipping" remain untested in this case, as their required facts (e.g., subtotal ≥ CNY 200, store-brand item, weekend order) were false.  
- The exact structure of the three conditions is inferred from this example, but other combinations of facts could theoretically apply in different scenarios.  

**Instance-Specific Guidance:**  
- Prioritize checking **b (Membership)** and **c (App channel)** first, as their combination directly maps to "CNY 20 off" in this instance.  
- If both are true, apply "CNY 20 off" unless overridden by a higher-priority condition (not observed here).
