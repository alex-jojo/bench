---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate the three conditions in **strict sequence**, applying the **first true condition** and ignoring subsequent conditions. If no conditions are true, apply the default. To determine condition truth:  
1. Check if merchandise subtotal (d) ≥ CNY 200 **first**. If true, check for store-brand items (e), membership (b), or app usage (c) to finalize 'Free shipping'.  
2. If (c AND e) is true, apply 'CNY 20 off'.  
3. If (b AND f) is true, prioritize 'CNY 20 off' over other promotions.  
4. If e is true alone, apply 'Double points'.  
5. Default to 'No promotion' if all conditions fail.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.

**Guardrails**:  
- Explicitly map e → 'Double points' regardless of other factors.  
- Strictly enforce condition evaluation order; do not re-evaluate after a match.  
- Prioritize 'CNY 20 off' when (b AND f) or (c AND e) are true.