# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to "No promotion" if no conditions match.

## Possible Strategies
1. Parse the order details into the six boolean facts (a-f)
2. Evaluate three ordered conditions in sequence:
   - Condition 1: First-time order (a) → "Double points"
   - Condition 2: Member status + store-brand item (b ∧ e) → "CNY 20 off"
   - Condition 3: App + subtotal ≥ CNY200 + weekend (c ∧ d ∧ f) → "Free shipping"
3. If none match, apply the default "No promotion"

## Retrieved Lessons
- From "promotion-determination-abstract-pattern": Conditions must use unique fact combinations, and evaluation order determines priority.
- From "OD-od07-h05": When a = false, b = false, and c ∧ d ∧ f = false (as in this case), the default "No promotion" applies.
- From "OD-od07-h17": When all three conditions fail, the default promotion is "No promotion" (contrary to some earlier examples, but consistent with the task description).

## Execution Checklist
1. Check if this is the customer's first order (a = prior_completed_orders == 0) → false (2 prior orders)
2. Check if membership status is "Member" (b) and includes store-brand item (e) → false (status is "Regular customer")
3. Check if order was placed through app (c), subtotal ≥ CNY200 (d), and on weekend (f) → false (subtotal 86, Wednesday)
4. If none of the above conditions are met, apply the default "No promotion"

## Cautions
- The exact mapping of conditions to promotions is inferred from examples and may require adjustment based on additional data.
- The default promotion ("No promotion") is applied only when all three conditions fail, as per the task definition.
- Environment feedback may override this logic if new condition definitions are revealed.

Current observations and environment feedback always override this skill.