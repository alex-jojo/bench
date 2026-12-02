

## Condition Evaluation Rules
1. Check if this is the customer's first order (prior_completed_orders == 0) → select 'Double points'
2. Else if subtotal ≥ CNY 200 → select 'CNY 20 off'
3. Else if store-brand item present or order on weekend → select 'Free shipping'
4. Default to 'No promotion' if all conditions fail

## Promotion Mapping
- 'Double points' = first order (condition 1)
- 'CNY 20 off' = subtotal ≥ CNY 200 (condition 2)
- 'Free shipping' = store-brand item or weekend order (condition 3)
- 'No promotion' = none of the above

## Fact Mapping
Map facts to conditions based on their explicit definitions in the task structure. Each fact appears exactly once across conditions and options.
