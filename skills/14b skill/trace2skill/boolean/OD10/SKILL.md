# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Evaluate the three ordered conditions in sequence (Condition 1 → Condition 2 → Condition 3), stopping at the first true condition.
2. Map promotions to conditions using the task structure: Double points → (a AND d), CNY 20 off → (e OR f), Free shipping → (b AND c). Default: 'No promotion' if all conditions fail.
3. Verify numeric thresholds (e.g., CNY 200) using exact values from the order.
4. Check membership_status: 'Regular customer' negates condition b (Member status).
5. Validate order_channel: 'App' confirms fact c (true), 'Website' makes it false.
6. Ensure all six facts (a-f) are used exactly once across conditions.
7. Recheck all conditions after incorrect feedback to verify assumptions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

- Conditions map to promotions as follows:
  - Condition 1: (a AND d) → 'Double points'
  - Condition 2: (e OR f) → 'CNY 20 off'
  - Condition 3: (b AND c) → 'Free shipping'
  - Default: 'No promotion' when all conditions fail.
- Always cross-check numeric thresholds (e.g., merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ CNY 200) against exact values.
- 'Regular customer' membership_status explicitly negates fact b (Member status), invalidating promotions dependent on it.
- Verify condition evaluation order strictly: Check Condition 1 first, then Condition 2, then Condition 3. Only apply the default after confirming all conditions are false.
- Example: In instance H03, a CNY 218 subtotal triggered 'CNY 20 off' via Condition 2 (e OR f). In instance H20, a subtotal of CNY 86 excluded promotions tied to condition d.

## References
Consult a linked note when its description applies to the order.

[Condition-Promotion Mapping Guide](references/condition-mapping.md): Detailed links between task conditions and their associated promotions.
[Fact Dependency Examples](references/fact-dependencies.md): Examples of order fields mapping to facts a-f, including edge cases like 'Regular customer' overriding membership status.
[Condition Evaluation Order](references/condition-evaluation.md): Rules for sequential checks and negation handling.
[Condition Evaluation Examples](references/condition-order.md): Strict evaluation order and default promotion rules.


## File references/condition-evaluation.md

```markdown
# Condition Evaluation Guidelines

## Sequential Evaluation
- Conditions must be evaluated in the exact order provided (Condition 1 → Condition 2 → Condition 3 → Default)
- Stop at the first true condition; do not evaluate subsequent conditions

## Explicit Negation Rules
- Membership status (b) is false if customer is 'Regular customer'
- Verify negation rules before applying logical AND/OR combinations

## Fact Mapping
- Map all six facts (a-f) to their corresponding task structure elements
- Use the provided condition syntax: single facts or combinations with AND/OR
```

## File references/condition-mapping.md

```markdown
# Condition-Promotion Mapping

Each condition maps to a specific promotion:
- **Condition 1**: (a AND d) → "Double points"
- **Condition 2**: (e OR f) → "CNY 20 off"
- **Condition 3**: (b AND c) → "Free shipping"
- **Default**: "No promotion"

Evaluate conditions in this exact sequence. Stop at the first true condition.
```

## File references/condition-order.md

```markdown
# Condition Evaluation Order Examples

## Strict Sequential Evaluation
- Always check Condition 1 first, then Condition 2, then Condition 3
- Verify all facts (a-f) against each condition, including order channel (c) and membership status (b)
- Avoid assuming a and b directly map to 'Double points'—derive this from the conditions' logical structure

## Default Promotion Rules
- Only apply the default promotion after confirming all three conditions are explicitly false
- Recheck all conditions to ensure no oversight
```

## File references/fact-dependencies.md

---
name: fact-dependencies
description: Examples of order field to fact mappings and edge cases
---

## Fact Mapping Examples

### Example 1: Membership Status
- Order field: "Membership status: Regular customer"
- Fact b: False (overrides default 'Member' assumption)

### Example 2: Subtotal Threshold
- Order field: "Merchandise subtotal: CNY 86"
- Fact d: False (below CNY 200 threshold)

## Edge Case Handling
Always prioritize explicit order field values over default assumptions. For instance, 'Regular customer' explicitly negates fact b, even if the customer has a history of membership.

