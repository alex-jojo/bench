---
name: OD-od06-h13
description: |
  **Skill:**
---

**Skill:**  
When an order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item (conditions `d` and `e`), the promotion applied is **"CNY 20 off"**.  

**Observations:**  
- This order meets `d` (CNY 218 subtotal) and `e` (store-brand item), triggering the second condition.  
- The submitted "Free shipping" was incorrect because the order was placed on **Wednesday** (`f` is false), ruling out weekend-specific promotions.  
- The default promotion ("No promotion") is only used if **all three conditions** are false.  

**Unresolved Alternatives:**  
- The exact mapping of facts to conditions (e.g., which facts compose the three conditions) is not fully known, as only the outcome of this instance is observed.  
- Other conditions (e.g., `a`, `b`, `c`) might still be relevant in different scenarios but were not triggered here.  

**Instance-Specific Guidance:**  
For orders with `d` and `e` true, prioritize **"CNY 20 off"** over other promotions. Verify the order day (`f`) to avoid misapplying weekend-specific offers.
