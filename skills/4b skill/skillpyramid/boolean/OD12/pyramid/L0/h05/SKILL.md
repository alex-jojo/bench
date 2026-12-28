---
name: OD-od12-h05
description: |
  The order has a membership status of \"Member\" (b), was placed via the app (c), includes a store-brand item (e), and was placed on Saturday (f). The three conditions are evaluated in order:
---

The order has a membership status of "Member" (b), was placed via the app (c), includes a store-brand item (e), and was placed on Saturday (f). The three conditions are evaluated in order:  
1. **b and c** (Member + App) → **CNY 20 off** (applies, as both facts are true).  
2. **e and f** (Store-brand + Saturday) → **Free shipping** (not checked, since condition 1 is true).  
3. **d** (subtotal ≥ 200) → **No promotion** (not applicable).  

The feedback confirms the submitted label "No promotion" is incorrect, ruling out the default. The correct promotion is **CNY 20 off**, as condition 2 (b and c) is the first true condition.  

**Skill**: If the customer is a "Member" and placed the order via the app, apply **CNY 20 off**.  
**Unresolved alternative**: Could the promotion be "Free shipping" if e and f are true? (Not tested in this case).  
**Instance-specific guidance**: Check "Member + App" first; if true, apply "CNY 20 off".
