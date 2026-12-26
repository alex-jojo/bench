

## Condition Evaluation Rules
1. Evaluate conditions in strict order: a → b → c → d → e → f
2. Map first true condition to its corresponding promotion:
   - a (first order) → Double points
   - b (member status) → Free shipping
   - c (app channel) → CNY 20 off
   - d (subtotal ≥200) → No promotion
   - e (store-brand item) → Double points
   - f (weekend) → Free shipping

## Promotion Selection Logic
Always use the first true condition's mapped promotion. If all conditions false, default to 'No promotion'.

Evaluate conditions in the specified order and select the first true condition to determine the promotion.

Check order details including subtotal, membership status, order channel, and store-brand items to assess promotion eligibility.
