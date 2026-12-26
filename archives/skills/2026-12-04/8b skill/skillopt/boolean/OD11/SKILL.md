

## Condition Evaluation Order
1. Always check conditions in this fixed sequence: a → b → c → d → e → f
2. Use the first true condition's associated promotion
3. Only use 'No promotion' if all conditions are false

## Promotion Mapping Rules
- Condition a (first order): 'Double points'
- Condition b (Member status): 'CNY 20 off'
- Condition c (App channel): 'Free shipping'
- Condition d (subtotal ≥200): 'CNY 20 off'
- Condition e (store-brand item): 'Free shipping'
- Condition f (Saturday/Sunday): 'Double points'

## Decision Logic
Evaluate conditions sequentially. The first true condition determines the promotion. If all false, default to 'No promotion'.

## Subtotal Threshold
Check if merchandise subtotal meets the CNY 200 threshold before considering other factors. This often determines eligibility for discounts.
