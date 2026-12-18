---
name: od-od12-h05
description: |
  Determines the applicable promotion by reusing a standardized condition evaluation skill for sequential fact checking.
---

# Promotion Decision with Condition Evaluation

## Purpose
Select the correct promotion based on sequential condition checks using a standardized evaluation process.

## When to Use
When determining promotions for orders that include store-brand items, app placements, or weekend orders, with conditions evaluated in a predefined sequence.

## Inputs / Expected Context
- Order facts: app usage (c), store-brand item (e), weekend placement (f)
- Predefined condition order: [c, e, f]
- Promotion mapping: "Double points" (c), "CNY 20 off" (e), "Free shipping" (f)

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions c, e, f | provides: first true condition result]
2. Map the first true condition to its corresponding promotion:
   - If app (c) is true → "Double points"
   - If store-brand (e) is true → "CNY 20 off"
   - If weekend (f) is true → "Free shipping"
3. Confirm the promotion selection aligns with the first true condition in the ordered list.

## Verification
Validate that the promotion corresponds to the first true condition in the specified order and that "No promotion" is excluded.

## Constraints / Guardrails
- Conditions must follow the exact order [c, e, f]
- Each fact (c, e, f) is used exactly once in the conditions
- The default "No promotion" applies only if all conditions are false

## Output
The promotion applied to the order ("Double points", "CNY 20 off", "Free shipping") based on the first true condition.
