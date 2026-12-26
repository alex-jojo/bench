# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
### Evaluation Workflow
1. Create a truth table for all six facts (a-f) based on order data
2. Evaluate conditions in strict sequence: check Condition 1 → Condition 2 → Condition 3
3. For each condition, validate logical operators (AND/OR) and fact combinations:
   - Condition 1: (e AND f) → "Double points"
   - Condition 2: (d AND e) → "CNY 20 off"
   - Condition 3: (f OR c) → "Free shipping"
4. Select the first true condition's corresponding promotion
5. Only default to "No promotion" after all three conditions are explicitly false

### Systematic Steps
- Explicitly map each fact (a-f) to potential condition requirements
- Check if 'Regular customer' negates membership status (fact b)
- Validate syntax (AND/OR operators) explicitly for each condition
- Cross-check numeric thresholds (e.g., CNY 200) against the exact `merchandise_subtotal_cny_before_discounts_excluding_shipping` value
- Apply logical negations: "Regular customer" status explicitly negates membership (fact b is false)

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Critical Evaluation Rules
- Conditions must be evaluated in the exact sequence provided, stopping at the first true condition
- Explicitly exclude false facts (e.g., "c=website order" is irrelevant)
- "Regular customer" definitively negates membership status (fact b)
- Always cross-check numeric thresholds (e.g., CNY 200) against the exact `merchandise_subtotal_cny_before_discounts_excluding_shipping` value
- Default to "No promotion" when all six facts (a-f) are false
- Fact-Condition Mapping: See [references/fact-condition-mapping.md](references/fact-condition-mapping.md) for structured relationships

### Promotion-Specific Examples
- When a=true (first order), b=true (Member), and e=true (store-brand item), select 'Double points' regardless of order day or merchandise subtotal.
- When a (first order), b (Member), c (app placement), and f (Saturday/Sunday) are all true, select 'Double points' as the promotion.
- If membership status is 'Member' (fact b: true), select 'Free shipping' (observed in instance H15).
- Example: When order facts include d (subtotal ≥200), e (store-brand item), and b (Member status), 'Free shipping' is the correct promotion.
- Instance H17: When only 'a' (first-time customer) is true, select 'CNY 20 off' even if other conditions are false.
- When a=true (first order), b=true (Member), and f=true (Saturday/Sunday), select 'CNY 20 off' even if d < CNY 200.
- When e=true (store-brand item) AND f=true (weekend order), select 'CNY 20 off' even if other conditions are false.

## References
Consult a linked note when its description applies to the order.

[references/fact-condition-mapping.md](references/fact-condition-mapping.md) - Structured fact-to-condition relationships for promotion evaluation
[Condition Structure Examples](references/condition-examples.md): See how to format conditions using facts a-f with AND/OR operators
[Condition Evaluation Checklist](references/condition-evaluation.md): Detailed syntax validation steps and examples


## File references/condition-evaluation.md

---
name: condition-evaluation-checklist
---

## Condition Evaluation Checklist

### Step 1: Parse Condition Syntax
- Identify logical operators (AND/OR) in each condition's structure
- Map operators to required fact combinations:
  - AND: All listed facts must be true
  - OR: Any listed fact being true satisfies the condition

### Step 2: Validate Facts Sequentially
1. **Condition 1 Check**:
   - Verify fact a (first order) is true
   - Verify fact e (store-brand item) is true
   - Verify fact f (weekend order) is true
   - If all true → select "Double points"

2. **Condition 2 Check** (only if Condition 1 failed):
   - Verify fact d (subtotal ≥200) is true
   - Verify fact e (store-brand item) is true
   - If both true → select "CNY 20 off"

3. **Condition 3 Check** (only if Conditions 1-2 failed):
   - Verify fact f (weekend order) is true OR fact c (app placement) is true
   - If either true → select "Free shipping"

4. **Default** (if all conditions failed):
   - Select "No promotion"

### Critical Rules
- Never skip conditions based on partial information
- Always evaluate in numerical order (1 → 2 → 3)
- Treat "Regular customer" as negation of fact b

## File references/condition-examples.md

## Condition Construction Guide

### Example 1:
Condition 1: a AND e AND f
(First order + store-brand item + weekend order)

### Example 2:
Condition 2: d AND e
(Subtotal ≥200 + store-brand item)

### Example 3:
Condition 3: f OR c
(Weekend order OR app placement)

Always use exactly three facts across conditions. Evaluate in order: Condition 1 → Condition 2 → Condition 3 → Default.

## File references/fact-condition-mapping.md

```markdown
# Fact-Condition Mapping

## Condition 1: Double points
- Fact a: First order (zero prior completed orders)
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday/Sunday

## Condition 2: CNY 20 off
- Fact d: Merchandise subtotal ≥ CNY 200
- Fact e: Order includes store-brand item

## Condition 3: Free shipping
- Fact f: Order placed on Saturday/Sunday
- Fact c: Order placed through the app

## Default: No promotion
- Applied only when all three conditions are false
```

