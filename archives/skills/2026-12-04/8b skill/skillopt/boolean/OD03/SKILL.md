

## Condition Evaluation Rules
1. Evaluate conditions in strict order: a → b → c → d → e → f
2. Select promotion corresponding to first true condition
3. Use 'No promotion' only if all conditions are false
4. Map conditions to promotions:
   - a: Double points
   - d: CNY 20 off
   - f: Free shipping
   - (default): No promotion

If order includes store-brand item OR placed on weekend, select 'Free shipping'

If order_channel is App and membership_status is Member, select 'Double points'

Default to 'No promotion' when none of the above conditions apply.
