# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read order data verbatim
2. Evaluate conditions sequentially (a → b → c → d → e → f)
3. Apply first true condition's mapped promotion
4. Default to 'No promotion' if all false
5. Verify exact syntax matching task structure
6. Prioritize store-brand items (e) and weekend purchases (f) in evaluation

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
1. Evaluate conditions in strict sequence: a → b → c → d → e → f; first true condition determines promotion
2. Verify store-brand items (e) explicitly before defaulting
3. Confirm Saturday/Sunday (f) prioritizes over subtotal (d) if applicable

### Field Verification
- Check 'product_brands' field exactly for store-brand status (e)
- Validate order_channel (app vs Website) case-sensitively
- Cross-reference 'Order Date' for weekend confirmation (f)
- Ensure all six facts (a-f) are evaluated in sequence

### Promotion Mapping
- a AND b = Double points
- c AND d = CNY 20 off
- e AND f = Free shipping
- All false = No promotion

## References
Consult a linked note when its description applies to the order.

[condition-evaluation.md](references/condition-evaluation.md) - Condition examples, evaluation order, and promotion mapping
[order-channel.md](references/order-channel.md) - Order channel validation guidelines
[classification-evidence.md](references/classification-evidence.md) - Field verification notes and critical fact validation


## File references/classification-evidence.md

## Field Verification Notes
- 'Third-party brands only' explicitly negates fact e
- 'Website' vs. 'App' channel must be verified exactly
- Order day (f) must be confirmed with explicit field data

### Critical Fact Mapping
| Fact | Promotion Mapping |
|-----|------------------|
| a | Double points (with b) |
| d | CNY 20 off (with c) |
| e | Free shipping (with f) |
| f | No promotion (if no other conditions) |

## File references/condition-evaluation.md

## Condition Evaluation Examples
- **App order + subtotal ≥200 (c AND d):** Apply 'CNY 20 off'
- **Store-brand item + weekend (e AND f):** Apply 'Free shipping'
- **First order + member (a AND b):** Apply 'Double points'

### Evaluation Order
Always check conditions in sequence (a → b → c → d → e → f). Saturday/Sunday (f) takes precedence over subtotal (d) if both true.

## File references/order-channel.md

## Order Channel Validation
- Compare order_channel values exactly (e.g., 'Website' ≠ 'app')
- Use case-sensitive matching for channel identifiers
- Document observed channel values in order records

