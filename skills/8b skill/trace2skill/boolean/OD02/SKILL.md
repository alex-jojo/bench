---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read all six facts (a-f) verbatim from the order. 2. Evaluate conditions in strict sequence: first check (d) subtotal ≥ CNY 200, then (e) store-brand item, then (f) weekend. 3. For each condition, verify facts directly (e.g., confirm 'product_brands' explicitly states 'store-brand'). 4. Apply the first true condition's mapped promotion. 5. If all false, use default (a/b). 6. Always validate the subtotal meets d's threshold before applying promotions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
1. **Strict Order**: Evaluate conditions in this exact sequence: (d) subtotal ≥ CNY 200 → (e) store-brand item → (f) weekend. Each fact (a-f) is used exactly once across conditions. Prioritize day-of-week checks (f) for 'Free shipping' to avoid redundant evaluations.
2. **Explicit Verification**: Confirm order_day explicitly (e.g., 'Saturday') for weekend promotions. Validate store-brand items (fact e) directly from order data. Ensure subtotal (fact d) meets exact thresholds (CNY 200) before applying promotions.
3. **Promotion Mapping**: Cross-check selected promotions against this guide:
   - **Double points** → (a AND b) OR (c AND e)
   - **CNY 20 off** → (d AND f) OR (b AND c)
   - **Free shipping** → (e AND f) OR (d AND c)
   - Default (no conditions met) → 'No promotion'

## References
Consult a linked note when its description applies to the order.

references/promotion-mapping.md
*Consult this guide for exact condition-promotion correlations and priority rules*
