# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions strictly in the specified sequence (Condition 1 → Condition 2 → Condition 3), stopping at the first true condition.
2. For each condition, explicitly verify all required facts (e.g., a AND f for Condition 1) against the order data.
3. Use logical operators (AND/OR) to combine facts when evaluating conditions (e.g., "d AND e" for Free shipping).
4. Validate order_day field against condition f (Saturday/Sunday) using exact string matching.
5. Treat conditions as opaque rules defined by the task, not direct promotion mappings.
6. Only apply the default promotion if all three conditions are explicitly false after validation.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Critical Facts
- **a** = First order (zero prior completed orders)
- **b** = Membership is 'Member' (false if 'Regular customer')
- **c** = Order placed through app
- **d** = Subtotal ≥ CNY 200
- **e** = Includes store-brand item
- **f** = Placed on weekend (Sat/Sun)

### Condition-Fact Mapping Table
| Condition | Required Facts |
|-----------|----------------|
| Condition 1 | [a AND f] |
| Condition 2 | [b AND c] |
| Condition 3 | [d AND e] |

### Promotion Examples
- **Free shipping**: Triggers when (d AND e) is true (e.g., H03: subtotal ≥ CNY 200 + store-brand item)
- **Double points**: Applies if (b AND c) is true (e.g., H06: Member + app order)
- **CNY 20 off**: Requires (a AND d) is true (e.g., first-time order with subtotal ≥ CNY 200)
- **No promotion**: Default when all conditions are false (e.g., H08: all facts false)

## References
Consult a linked note when its description applies to the order.

[Condition Evaluation Examples](references/condition-evaluation.md): Detailed examples of how to combine facts using AND/OR operators and validate conditions step-by-step.
[Condition-Fact Mapping](references/condition-mapping.md): Structured reference for evaluating conditions against order facts.
[Validation Case Studies](references/condition-checks.md): Examples of real-world order validation and promotion application.


## File references/condition-checks.md

```markdown
# Condition Evaluation Examples

## Membership Status Check
If order contains 'Regular customer', fact b is false even if 'Member' is listed elsewhere.

## Store-brand Item Verification
Explicitly look for 'Includes a store-brand item' in the order details to confirm fact e.

## Weekend Order Check
Verify the order date against Sat/Sun to confirm fact f.

## Default Promotion Logic
Only select 'No promotion' after confirming:
- All three conditions are false
- No conflicting facts were missed

## Example: H03
Order has d (subtotal ≥ CNY 200) and e (store-brand item) → Condition 3 is true → Free shipping applied.
```

## File references/condition-evaluation.md

## Condition Evaluation Guide

### Key Rules:
- Check conditions in the specified order (Condition 1 → 2 → 3).
- Use logical operators (AND/OR) to combine facts when evaluating conditions.
- Example: If an order has facts d (subtotal ≥ CNY 200) and e (store-brand item), the condition "d AND e" is true.
- Only use the default promotion if all three conditions are explicitly false after evaluation.
- Always verify order facts (e.g., order_channel) directly from the input, not assumptions.

## File references/condition-mapping.md

```markdown
# Condition-Fact Mapping Guide

## Evaluation Order
1. Check if condition 1 is met using facts [a AND f]
2. Check if condition 2 is met using facts [b AND c]
3. Check if condition 3 is met using facts [d AND e]

## Date Validation
- For condition f (weekend order), compare order_day field exactly to "Saturday" or "Sunday"
- Never assume day of week from date formatting
```

