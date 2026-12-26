

## Promotion Evaluation Rules
1. Evaluate conditions in strict order (Condition 1 → Condition 2 → Condition 3)
2. Each condition must use unique facts from a-f (no repetition across conditions)
3. If any condition is true, apply its mapped promotion and stop evaluation
4. If all conditions are false, apply the default promotion

## Fact-Condition Mapping & Evaluation Protocol
- **Condition 1**: Requires fact a (first order) AND fact c (app channel)
- **Condition 2**: Requires fact d (subtotal ≥ CNY200) AND fact e (store-brand item)
- **Condition 3**: Requires fact f (weekend order) OR fact b (member status)
- **Default**: Apply only when all three conditions are explicitly false

**Evaluation Rules**:
- Always check conditions in sequence (1→2→3)
- For AND: all facts must be true
- For OR: at least one fact must be true
- Stop evaluation at the first true condition

## Critical Implementation Notes
- Never assume a single fact determines a condition - always verify exact combinations
- Default promotion is only applicable after explicitly confirming all conditions are false
- Logical operators (AND/OR) must be applied exactly as specified in the task structure

## Promotion Selection Rules

- If the merchandise subtotal is at least CNY 200 **and** the customer is a 'Regular customer', apply **'CNY 20 off'**.
- If this is the customer's first order (zero prior completed orders) **and** they are a 'Member', default to **'No promotion'** unless a higher-priority condition is met.
