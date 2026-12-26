---
name: OD-od12-h05
description: |
  The example shows that the customer is a member (b), placed via app (c), includes a store-brand item (e), and ordered on Saturday (f). The subtotal is below 200 (d is false). The three conditions likely evaluate as:
---

The example shows that the customer is a member (b), placed via app (c), includes a store-brand item (e), and ordered on Saturday (f). The subtotal is below 200 (d is false). The three conditions likely evaluate as:

1. **Condition 1**: (b AND c) → Member and app → False (only b is true, c is true, but AND requires both).  
2. **Condition 2**: (e AND f) → Store-brand and weekend → True (both e and f are true).  

Since the first true condition is **Condition 2**, the promotion corresponds to **store-brand + weekend**. The correct label is **"CNY 20 off"** (as store-brand items often qualify for discounts).  

**Skill**:  
If an order includes a store-brand item **and** is placed on a weekend, apply **"CNY 20 off"**.  

**Unresolved alternative**: Could "Free shipping" also apply for weekend orders? The example’s feedback rules out "No promotion," but the conditions and facts do not explicitly link "Free shipping" to weekend orders. The evidence supports "CNY 20 off" as the first true condition.
