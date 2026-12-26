# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Verify order_channel field verbatim: 'app' ≠ 'Website'
2. Confirm all six facts (a-f) explicitly from order data
3. Evaluate conditions in strict sequence (Condition 1 → 2 → 3), stopping at the first true condition
4. Apply the corresponding promotion label from condition mappings (see references/condition-promotion-mapping.md)
5. Only apply default promotion if all conditions are false

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition-Promotion Mapping (Task-Compliant)
- Condition 1: (a AND c) → "Double points"
- Condition 2: (d AND e) → "CNY 20 off"
- Condition 3: (b AND f) → "Free shipping"
- Default: "No promotion"

### Evaluation Rules
- Each fact (a-f) is used exactly once across conditions
- Conditions must be evaluated in strict sequence
- Promotion labels must match condition logic

Promotion conditions observed:
- 'Double points' applies when:
  - (a AND c) [First order, app placement]
  - (c AND d) [App placement, subtotal ≥200]
- 'CNY 20 off' applies when: (d AND e) [Subtotal ≥200, store-brand item]
- 'Free shipping' applies when: (b AND f) [Member, weekend order]
- Conditions are evaluated in order; first true condition determines promotion
- Default is 'No promotion' if all conditions fail

Example H08: When order_day is Saturday/Sunday (f=true) AND merchandise_subtotal ≥ CNY 200 (d=true) AND membership is 'Member' (b=true), promotion is 'Free shipping'.

Example H10: When order was placed via app (c=true) AND subtotal ≥200 CNY (d=true), 'Double points' was correctly applied.

Example: If the order was placed via the app (c=true) AND contains a store-brand item (e=true), select 'CNY 20 off' only if d is also true.

## References
Consult a linked note when its description applies to the order.

[Condition-Promotion Mapping](references/condition-promotion-mapping.md): Task-compliant condition-to-promotion associations
[Condition-Fact Mapping](references/condition-fact-mapping.md): Detailed fact dependencies for each condition
[Condition Evaluation Examples](references/condition-evaluation-examples.md): Test cases showing how facts trigger conditions


## File references/condition-evaluation-examples.md

```markdown
# Condition Evaluation Examples

## Example 1: Condition 1 (a AND c)
- Facts: a (First order), c (App)
- Result: Condition 1 applies → 'Double points'

## Example 2: Condition 2 (d AND e)
- Facts: d (CNY 218 subtotal), e (store-brand item)
- Result: Condition 2 applies → 'CNY 20 off'

## Example 3: Condition 3 (b AND f)
- Facts: b (Member), f (Saturday order)
- Result: Condition 3 applies → 'Free shipping'

## Example 4: Default Case
- No facts match any condition → 'No promotion'
```

## File references/condition-fact-mapping.md

```markdown
# Condition-Fact Mapping

## Fact Usage
Each fact (a-f) appears in exactly one condition:
- a: Condition 1
- b: Condition 3
- c: Condition 1
- d: Condition 2
- e: Condition 2
- f: Condition 3
```

## File references/condition-promotion-mapping.md

```markdown
# Condition-Promotion Mapping

## Task-Compliant Structure
Each condition uses unique facts (no overlaps):
- Condition 1: (a AND c) → "Double points"
- Condition 2: (d AND e) → "CNY 20 off"
- Condition 3: (b AND f) → "Free shipping"
- Default: "No promotion"
```

