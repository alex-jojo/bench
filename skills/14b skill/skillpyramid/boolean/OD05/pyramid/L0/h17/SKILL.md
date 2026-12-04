---
name: OD-od05-h17
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (`d` is true), the promotion applied is **"Free shipping"**. This overrides other conditions, even if the customer is a member (`b`), placed the order via the app (`c`), or meets other criteria.  

**Observations from H17:**  
- `d` is true (subtotal = CNY 218).  
- The submitted label **"CNY 20 off"** is incorrect, confirming that `d` triggers **"Free shipping"** instead.  
- Other facts (e.g., `b`, `c`) are irrelevant here because the first true condition (`d`) takes precedence.  

**Unresolved Alternatives:**  
- The exact order of conditions is unknown, but `d` must be the first condition tested.  
- No evidence yet rules out other conditions (e.g., `b` and `c` together) being valid in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking `d` (subtotal ≥ CNY 200) first. If true, apply **"Free shipping"** regardless of other factors.
