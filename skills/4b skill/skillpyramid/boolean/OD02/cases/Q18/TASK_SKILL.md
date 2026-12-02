# Condition-Based Promotion Assignment for App + Store-Brand Item

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence, considering the order's facts.

## Possible Strategies
Evaluate conditions in the order: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend). The first true condition determines the promotion. If none are true, apply "No promotion".

## Retrieved Lessons
- **condition-based-promotion-assignment**: Evaluates conditions in sequence to apply the first true condition's promotion.
- **OD-od02-h12**: Applies "Free shipping" when order is placed through the app (c) and includes a store-brand item (e).
- **OD-od02-h17**: Applies "Double points" when the order includes a store-brand item (e).
- **OD-od02-h10**: Applies "CNY 20 off" when the subtotal meets condition d (≥ 200).

## Execution Checklist
1. **Check condition a**: This is the customer's first order (prior_completed_orders = 0). True → Apply promotion for a. However, no direct promotion is defined for a in the retrieved skills.
2. **Check condition b**: Membership status is "Member". True → Apply promotion for b. No defined promotion for b.
3. **Check condition c**: Order placed through the app. True → Apply promotion for c. No defined promotion for c.
4. **Check condition d**: Subtotal is 86 CNY (less than 200). False → Skip.
5. **Check condition e**: Order includes a store-brand item. True → Apply "Double points" (from OD-od02-h17).
6. **Check condition f**: Order placed on Saturday/Sunday. False → Skip.

Since condition e is the first true condition in the sequence (after a, b, c), the promotion is "Double points".

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- If no conditions are true, apply "No promotion".
- Ensure all facts are used exactly once across the three conditions.
- The promotion for condition a is not explicitly defined in the retrieved skills, so the first true condition after a, b, c is e, which maps to "Double points".