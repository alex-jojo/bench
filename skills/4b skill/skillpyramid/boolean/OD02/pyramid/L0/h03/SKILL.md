---
name: OD-od02-h03
description: |
  The order includes a store-brand item (e = true), which triggers the \"CNY 20 off\" promotion. The conditions are evaluated in order, and since \"e\" is true, the promotion is \"CNY 20 off\". The submitted label \"Double points\" was incorrect, confirming that the correct promotion is \"CNY 20 off\".
---

The order includes a store-brand item (e = true), which triggers the "CNY 20 off" promotion. The conditions are evaluated in order, and since "e" is true, the promotion is "CNY 20 off". The submitted label "Double points" was incorrect, confirming that the correct promotion is "CNY 20 off".

**Skill:**  
If the order includes a store-brand item (e = true), apply "CNY 20 off". If the order has a first order (a = true) and is placed via the app (c = true), apply "Double points". If the subtotal is ≥ CNY 200 (d = true) or the order is on a weekend (f = true), apply "Free shipping". Otherwise, apply "No promotion".  

**Instance-specific guidance:**  
- Store-brand items (e) directly trigger "CNY 20 off" regardless of other conditions.  
- The feedback confirms that "Double points" was incorrect, so the correct promotion is "CNY 20 off".  
- Unresolved alternative: If the conditions were structured differently (e.g., "a" and "e" together), but the evidence rules out this possibility.
