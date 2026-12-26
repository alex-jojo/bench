

## Condition Evaluation Rules
1. Check conditions in this order: a → b → c → d → e → f
2. Apply first true condition's mapped promotion
3. Use 'No promotion' only if all conditions fail
4. Map conditions to promotions:
   - a (first order) → 'Double points'
   - b (Member) → 'CNY 20 off'
   - c (app) → 'CNY 20 off'
   - d (subtotal ≥200) → 'Free shipping'
   - e (store-brand) → 'CNY 20 off'
   - f (Saturday/Sunday) → 'Free shipping'

## Promotion Selection Guidance
Always verify:
1. Exact fact matches without inference
2. Condition syntax (AND/OR combinations)
3. Sequential evaluation order
4. First true condition's mapped promotion before selecting

## Membership Priority
Check membership status (fact b) first as it is a key differentiator for promotions. Non-members should trigger default conditions unless other factors override.

## Fact-Based Decision Making
Check for specific facts (membership status, order channel, subtotal, store-brand items, order day) to identify applicable conditions and map to promotions.
