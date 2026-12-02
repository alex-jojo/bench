

## Promotion Evaluation Rules
1. Evaluate conditions in the exact order they are presented (Condition 1 → Condition 2 → Condition 3)
2. Apply the promotion corresponding to the **first true condition**
3. Only use the default promotion ('No promotion') when **all three conditions are explicitly false**

## Condition Evaluation Guidelines
- Treat each condition as a separate boolean check
- Do not assume any condition is true unless explicitly validated by the input facts
- Order matters: later conditions are only evaluated if earlier ones are false

## Promotion Mapping Rules
Each promotion corresponds to specific fact combinations:
- **Double points**: First order (a) AND membership status (b)
- **CNY 20 off**: Subtotal ≥ CNY 200 (d) AND store-brand item (e)
- **Free shipping**: Store-brand item (e) AND (first order (a) OR subtotal ≥ CNY 200 (d) OR weekend order (f))
- **No promotion**: Default when all conditions fail

## Default Handling
Only apply the default promotion ('No promotion') when all explicit conditions (a-f) are false, even if the order includes a store-brand item (e).
