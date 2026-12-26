# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

Validate all six facts against the order data before applying any promotion. Use a sequential checklist to ensure conditions are evaluated in the defined order (c → d → e), with no skips or reorders. Always align the selected promotion with the evaluated condition's defined criteria. Verify membership_status field explicitly (e.g., 'Regular customer' makes fact b false).

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Verification Checklist
- Confirm all six facts (a-f) against order data
- Cross-check 'order_channel' for 'app' vs 'website' (fact c)
- Verify subtotal meets CNY 200 threshold exactly (fact d)
- Confirm store-brand item presence (fact e)

### Condition-Option Mapping
1. **App channel (c)** → "Double points"
2. **Subtotal ≥200 (d)** → "CNY 20 off"
3. **Store-brand item (e)** → "Free shipping"
4. **Weekend (f)** → "No promotion"

### Evaluation Order
Process conditions in this strict sequence: **c → d → e**. Use the first true condition. If all false, default to "No promotion".

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Guide](references/condition-mapping.md) - Detailed logic for aligning facts to promotions


## File references/condition-mapping.md

## Condition-Promotion Mapping

| Condition | Promotion        |
|----------|------------------|
| a        | Free shipping    |
| b        | Double points    |
| c        | CNY 20 off       |
| d        | Free shipping    |
| e        | CNY 20 off       |
| f        | Double points    |

