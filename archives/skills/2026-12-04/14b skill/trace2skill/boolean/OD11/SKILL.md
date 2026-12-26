# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Verify membership status first: 'Regular customer' makes fact b false.
2. Explicitly verify order_channel (app vs. website) against fact c.
3. Evaluate conditions in strict sequence (Condition 1 → Condition 2 → Condition 3), stopping at the first true condition.
4. For each condition, systematically validate all applicable facts (a-f) using logical operators (AND/OR) as defined.
5. Explicitly check merchandise subtotal (fact d) against CNY 200 thresholds for promotions requiring this fact.
6. Cross-reference all order facts against conditions in sequence. Consult references/condition-evaluation.md and references/condition-mapping.md for detailed steps.

## Store Evidence
Use the observations recorded for this store to guide the choice.

Key patterns from error records:
- Conditions must be evaluated in strict sequence (not by fact-promotion associations).
- The CNY 200 subtotal threshold (fact d) must be explicitly checked for promotions requiring it.
- Map facts to conditions systematically: each of the six facts (a-f) occurs exactly once across the three conditions.
- Verify order_channel explicitly (e.g., 'Website' vs. 'App')
- Check for first-order status (a), membership (b), and subtotal (d) before applying conditions
- Confirm store-brand item (e) and weekend order (f) only if earlier conditions fail
- Conditions require explicit logical combinations of facts (AND/OR), not single facts alone.
- Membership status 'Regular customer' definitively negates fact b (Member status) and must be checked first in all condition evaluations.
- Default promotion is only applicable when all three conditions are explicitly false.
- If all three ordered conditions evaluate to false, **always select the default promotion** as per the task's explicit rule.
- When the merchandise subtotal is at least CNY 200 (fact d), the 'CNY 20 off' promotion applies. Prioritize numerical threshold checks for discount eligibility.
- Evaluate conditions in strict sequence: check if any of the three promotion conditions are met. If none are satisfied, apply the default 'No promotion' option. Conditions must be tested explicitly and in order, as the first true condition determines the outcome.

## References
Consult a linked note when its description applies to the order.

[Condition Evaluation Steps](references/condition-evaluation.md): Detailed workflow for ordered condition checks and fact mapping
[Condition Mapping Guide](references/condition-mapping.md): Detailed examples of fact-to-condition alignment
[Condition Evaluation Examples](references/condition-examples.md): Concrete cases for promotion condition application


## File references/condition-evaluation.md

```markdown
# Condition Evaluation Workflow

## Step 1: Order Fact Mapping
- Assign each of the six facts (a-f) to one of the three conditions, ensuring no fact is reused.

## Step 2: Sequential Evaluation
- Check Condition 1: Does it match any fact/combination? If true, select its mapped promotion.
- If false, check Condition 2: Repeat the check.
- If false, check Condition 3: Repeat the check.

## Step 3: Default Promotion
- If all conditions are false, apply the default promotion.

## Validation Tip
- Mentally simulate all three conditions for each promotion option before finalizing a choice.
```

## File references/condition-examples.md

# Condition Evaluation Examples

## Example 1: CNY 20 off Promotion
- **Condition**: (d) Merchandise subtotal ≥ CNY 200
- **Order Facts**: d = true
- **Result**: 'CNY 20 off' applied

## Example 2: Default Promotion
- **Conditions**: a = false, b = false, c = false
- **Result**: 'No promotion' applied per task rule

## File references/condition-mapping.md

```markdown
# Condition Mapping Guide

## Fact-to-Condition Alignment

### Condition 1: Free Shipping
- Requires (a AND d)
- Check: Is this the customer's first order (a)? Is subtotal ≥ CNY 200 (d)?

### Condition 2: CNY 20 off
- Requires (f AND c)
- Check: Was order placed on weekend (f)? Was it placed through the app (c)?

### Condition 3: Double points
- Requires (b AND e)
- Check: Is customer a Member (b)? Does order include store-brand item (e)?
```

