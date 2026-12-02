# Promotion Selection by Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion by evaluating conditions in the specified order and selecting the first true condition's mapped option.

## Possible Strategies
Evaluate conditions in the order: d (subtotal ≥ CNY 200) > e (store-brand item) > f (weekend) > a (first order) > b (membership) > c (app channel). Apply the promotion associated with the first true condition. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **Condition Priority**: Conditions must be evaluated in strict order: d > e > f > a > b > c. This ensures consistency with shared logic.
- **Promotion Mapping**: 
  - d (subtotal ≥ CNY 200) → "CNY 20 off"
  - e (store-brand item) → "Free shipping"
  - f (weekend) → "Double points"
  - a (first order) → "Double points"
  - b (membership) → "Double points"
  - c (app channel) → "Free shipping" (but explicitly ruled out by feedback)
- **Default Rule**: If no conditions are met, apply "No promotion".

## Execution Checklist
1. **Check Subtotal (d)**: Verify if the merchandise subtotal is ≥ CNY 200. In this case, the subtotal is 218 CNY, so **d is true**.
2. **Check Store-Brand Item (e)**: Confirm if the order includes a store-brand item. The order includes a store-brand item, so **e is true**. However, since **d is already true**, this condition is not evaluated further.
3. **Check Weekend (f)**: Confirm if the order was placed on Saturday/Sunday. The order was placed on Saturday, so **f is true**. However, since **d is true first**, this condition is not considered.
4. **Check First Order (a)**: Verify if this is the customer's first order. The customer has zero prior completed orders, so **a is true**. But **d is true first**, so this condition is not evaluated further.
5. **Check Membership (b)**: Confirm if the customer is a member. The customer is a member, so **b is true**. However, **d is true first**, so this condition is not evaluated further.
6. **Check App Channel (c)**: Verify if the order was placed through the app. The order was placed through the website, so **c is false**.

## Cautions
- **Strict Condition Order**: Always evaluate conditions in the exact order: d > e > f > a > b > c. Weekend (f) may override other factors if it is the first true condition.
- **Feedback Override**: If feedback rules out a condition (e.g., "Free shipping" is ruled out), adjust the evaluation accordingly.
- **Default Rule**: If all conditions are false, apply "No promotion".

Current observations and environment feedback always override this skill.