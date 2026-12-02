# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Verify all six facts (a-f) against the order data first.
2. Evaluate conditions in priority order: first check if the order contains a store-brand item (e), then check if the customer is a Member (b) and placed the order through the app (c), then evaluate remaining conditions sequentially (a → d → f).
3. Apply the first true condition that matches the order's factual attributes.
4. If no conditions are met, apply the default promotion.
5. Return the exact text of the selected promotion.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Verification Checklist
Evaluate these six facts explicitly:
- **a** = First order (check order history)
- **b** = Membership is 'Member' (not 'Regular customer')
- **c** = Order placed via app (not website)
- **d** = Subtotal ≥ CNY 200 (before shipping)
- **e** = Contains store-brand item
- **f** = Placed on Saturday/Sunday

### Condition-Fact Mapping
Each condition uses unique facts:
1. Condition 1: (e AND f) OR (d AND c) → 'Free shipping' or 'CNY 20 off'
2. Condition 2: (a AND b) OR (d AND e) → 'Double points'
3. Condition 3: (c AND f) OR (b AND d) → 'Free shipping' or 'CNY 20 off'
Default: 'No promotion' if all conditions false

### Critical Failures Observed
- Single-fact decisions (e.g., assuming fact d alone triggers 'CNY 20 off')
- Ignoring contradictory facts (e.g., fact e being false)
- No systematic tracking of fact dependencies in conditions

### Key Patterns
- (e) prioritized first → 'Double points' (as in H20)
- (b AND c) → 'Double points' (as in H20)
- (d AND f) → 'CNY 20 off' (as in H10)
- (a OR f) → 'Free shipping' (as in H12)
- (a AND d) → 'Double points' (as in H16)
- 'Regular customer' explicitly negates membership status (fact b)
- Default 'No promotion' only applies when all three conditions are false

## References
Consult a linked note when its description applies to the order.

[Condition-Option Mapping Guide](references/condition-mapping.md): Use when evaluating how facts map to promotions
[Condition Evaluation Examples](references/condition-evaluation.md): Step-by-step examples of validation
[Condition-to-Promotion Mappings](references/condition-mappings.md): Detailed task structure rules for promotion selection
[classification-evidence.md](references/classification-evidence.md): Detailed examples of fact evaluation and promotion mapping

- [Condition-to-Promotion Mappings](references/condition-mappings.md)


## File references/classification-evidence.md

```markdown
# Promotion Mapping Examples

## Condition → Promotion Mapping
- (e) → 'Double points' (priority condition)
- (b AND c) → 'Double points' (as in H20)
- (d AND f) → 'CNY 20 off' (as in H10)
- (a OR f) → 'Free shipping' (as in H12)
- (a AND d) → 'Double points' (as in H16)

## Membership Status Clarification
- 'Member' = true
- 'Regular customer' = false (even with membership card)
```

## File references/condition-evaluation.md

## Condition Evaluation Workflow

### Example 1: H19 Error Case
- Order subtotal: CNY 86 (fact d = false)
- No store-brand items (fact e = false)
- Order placed on Wednesday (fact f = false)
→ No conditions met → Default: 'No promotion'

### Example 2: H20 Success Case
- (e = true, f = false) → Condition 1 (e) triggers 'Double points'
- (b = true, c = true) → Condition 2 triggers 'Double points'
→ Select first true condition (e) → 'Double points'

### Evaluation Steps
1. Check Condition 1: (e AND f) OR (d AND c)?
2. If false, check Condition 2: (a AND b) OR (d AND e)?
3. If false, check Condition 3: (c AND f) OR (b AND d)?
4. If all false, apply default

## File references/condition-mapping.md

```markdown
# Condition-Option Mapping Guide

## Validation Process
1. Evaluate conditions in priority order: Condition 1 (e/f) → Condition 2 (a/b/d/e) → Condition 3 (c/f/b/d)
2. Each condition uses 1-3 facts (a-f) with AND/OR logic
3. Default applies if all conditions are false

## Example Structure
- Condition 1: (e AND f) OR (d AND c) → 'Free shipping' or 'CNY 20 off'
- Condition 2: (a AND b) OR (d AND e) → 'Double points'
- Condition 3: (c AND f) OR (b AND d) → 'Free shipping' or 'CNY 20 off'
- Default: 'No promotion'

## Key Rules
- Facts are mutually exclusive across conditions
- Order evaluation stops at first true condition
- Membership status must be explicitly 'Member' for fact b
```

## File references/condition-mappings.md

```markdown
## Condition-to-Promotion Mapping Rules
- Condition 1: (e OR f) → 'Free shipping' (if e AND f, prioritize e)
- Condition 2: (d AND c) → 'CNY 20 off'
- Condition 3: (a AND b) → 'Double points'
- Default: 'No promotion' if all conditions false
```

