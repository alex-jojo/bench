# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read the order and extract all six facts (a-f).
2. Map each fact to the three conditions using the Store Evidence table.
3. Evaluate conditions in strict order (Condition 1 → 2 → 3), applying the first true condition.
4. Validate numeric thresholds (e.g., CNY 200) and order channel against explicit order fields.
5. Verify all required facts for each condition before selection.
6. Apply the first true condition's promotion, ignoring subsequent conditions.
7. Use the condition-fact mapping reference to avoid misassociations.
8. Ensure each of the six facts (a-f) is used exactly once across all conditions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

| Condition | Required Facts |
|----------|----------------|
| Condition 1 | (a OR d) |
| Condition 2 | (b AND f) |
| Condition 3 | (c AND e) |
| Default | None |
*Note: a = First order; b = Member status; c = App order; d = Subtotal ≥ CNY 200; e = Store-brand item; f = Weekend order*

**Evaluation Rules**:
- Conditions must be checked sequentially; higher-priority conditions override lower ones even if multiple are true.
- Maintain a 1:1 mapping between facts (a-f) and condition components.
- Example: When condition 1 (a OR d) is true, select "Double points" even if condition 3 (c AND e) seems more valuable.
- Example: When a=first order (prior_completed_orders=0) and f=weekend order, condition 1 is true and must override the default.

## References
Consult a linked note when its description applies to the order.

[Condition-Fact Mapping](references/condition-mapping.md): Detailed table linking each of the six facts (a-f) to their corresponding conditions and promotions.
[Condition Evaluation Examples](references/condition-evaluation.md): Logical examples for AND/OR condition application.
[Promotion Condition Mappings](references/condition-mappings.md): Detailed promotion-to-fact relationships.


## File references/condition-evaluation.md

## Condition Evaluation Examples

### Example 1: Double points
Condition: (a OR d)
- Check if (first order) OR (subtotal ≥ CNY 200)

### Example 2: CNY 20 off
Condition: (b AND f)
- Verify if (Member status AND weekend order)

### Example 3: Free shipping
Condition: (c AND e)
- Confirm if (app order AND store-brand item)

### Example 4: No promotion
Default when all conditions fail.

## File references/condition-mapping.md

```markdown
# Condition-Fact Mapping

## Fact-to-Condition Relationships

| Fact | Condition | Promotion |
|------|-----------|-----------|
| a (first order) | Condition 1 | Double points |
| b (Member) | Condition 2 | CNY 20 off |
| c (app order) | Condition 3 | Free shipping |
| d (≥CNY200) | Condition 1 | Double points |
| e (store-brand) | Condition 3 | Free shipping |
| f (weekend) | Condition 2 | CNY 20 off |

## Evaluation Order
1. Check Condition 1: (a OR d)
2. Check Condition 2: (b AND f)
3. Check Condition 3: (c AND e)
4. Default: No promotion if all fail
```

## File references/condition-mappings.md

```markdown
# Promotion Condition Mappings

- **Double points**: Requires (a OR d)
- **CNY 20 off**: Requires (b AND f)
- **Free shipping**: Requires (c AND e)
- **No promotion**: Default when all conditions fail
```

