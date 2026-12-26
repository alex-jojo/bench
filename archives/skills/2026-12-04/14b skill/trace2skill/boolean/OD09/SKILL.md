# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Explicitly verify all six facts (a-f) against order data:
   - Check order_channel for fact c (app vs Website)
   - Validate membership status (b = 'Member', 'Regular customer' = false)
   - Validate numeric thresholds (e.g., CNY 200 subtotal)
2. Evaluate conditions in strict sequence:
   - Condition 1: (a AND d) → 'Double points'
   - Condition 2: (b AND f) → 'CNY 20 off'
   - Condition 3: (c OR e) → 'Free shipping'
   - Use the first true condition; default to 'No promotion' if all false
3. Map facts to promotions using the structured table in Store Evidence
4. Avoid assumptions: verify every condition explicitly

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition-Promotion Mapping
| Condition | Required Facts | Promotion |
|----------|----------------|-----------|
| Condition 1 | a (first order) AND d (subtotal ≥ CNY 200) | Double points |
| Condition 2 | b (Member status) AND f (weekend order) | CNY 20 off |
| Condition 3 | c (app order) OR e (store-brand item) | Free shipping |
| Default | None | No promotion |

**Fact Usage Constraint**: All six facts (a-f) are used exactly once across conditions.

**Critical Failures**: Misapplied condition order (e.g., selecting 'Free shipping' without checking higher-priority conditions). Verified that 'Regular customer' explicitly negates fact b.

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Examples](references/condition-mapping.md) - Validated condition logic with unique fact usage
[Condition Evaluation Order](references/condition-evaluation.md) - Steps for sequential condition checking
[Condition-Fact Mapping](references/classification-evidence.md) - Table of fact-to-condition relationships


## File references/classification-evidence.md

```markdown
# Condition-Fact Mapping

## Condition 1: Double points
- Requires: (a AND d)

## Condition 2: CNY 20 off
- Requires: (b AND f)

## Condition 3: Free shipping
- Requires: (c OR e)

## Default: No promotion
- Applies when all conditions are false
```

## File references/condition-evaluation.md

## Condition Evaluation Protocol
1. Always evaluate conditions in the exact sequence: Condition 1 → 2 → 3
2. For each condition:
   a. Check if all required facts are true
   b. Use AND/OR logic as specified
   c. Stop at the first true condition
3. If all conditions are false, apply the default promotion
Example: If Condition 1 requires (a AND d), verify both facts before proceeding

## File references/condition-mapping.md

## Condition Mapping Examples

### Example 1: Double points
- **Facts**: a (first order), d (subtotal ≥ CNY 200)
- **Logic**: (a AND d) → Double points

### Example 2: CNY 20 off
- **Facts**: b (Member), f (weekend order)
- **Logic**: (b AND f) → CNY 20 off

### Example 3: Free shipping
- **Facts**: c (app order) OR e (store-brand item)
- **Logic**: (c OR e) → Free shipping

> ⚠️ All six facts (a-f) are used exactly once across conditions.

