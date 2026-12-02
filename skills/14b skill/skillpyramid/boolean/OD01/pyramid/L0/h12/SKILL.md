---
name: OD-od01-h12
description: |
  **Skill:**
---

**Skill:**  
If the order includes a store-brand item (`e`), apply **"CNY 20 off"**. Otherwise, if the order subtotal is ≥ CNY 200 **and** placed on a weekend (`d` AND `f`), apply **"Free shipping"**. If neither applies, check for other conditions (e.g., app order + membership). Default to **"No promotion"** if all fail.  

**Observations from H12:**  
- `e` is false (third-party brands only), so "CNY 20 off" is ruled out.  
- `d` (subtotal ≥ 200) and `f` (Saturday) are both true → triggers **"Free shipping"**.  
- `c` (app order) is true but not part of the condition that applied here.  

**Unresolved Alternatives:**  
- The structure of the three conditions is not fully confirmed (e.g., whether `c` or `a`/`b` are part of other conditions).  
- The default promotion remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize checking for `e` (store-brand item) first. If false, verify `d` AND `f` for "Free shipping". Avoid assuming `c` (app order) affects this condition unless explicitly tied to another rule.
