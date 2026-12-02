# Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on store rules, evaluating conditions in order of priority: app + store-brand item, then subtotal + store-brand item, then weekend placement. Apply the first true condition; default to "No promotion" if none apply.

## Possible Strategies
1. Check if the order meets the app + store-brand item criteria (c and e). If true, apply "Double points" promotion.
2. If not, check if the order meets the subtotal + store-brand item criteria (d and e). If true, apply "CNY 20 off" promotion.
3. If not, check if the order was placed on a weekend (f). If true, apply "Free shipping" promotion.
4. If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h06**: "Double points" applies when order is placed via app (c) and includes a store-brand item (e), unless membership status (b) is true and first condition.
- **OD-od09-h19**: "CNY 20 off" applies when subtotal ≥ CNY 200 (d) and store-brand item (e), after checking higher-priority conditions.
- **OD-od09-h13**: "CNY 20 off" applies when membership (b) and store-brand item (e) are true, after checking first condition.

## Execution Checklist
- **Check condition 1**: Is the order placed via app (c) and includes a store-brand item (e)? 
  - **c = true**, **e = true** → Apply "Double points" promotion.
- **Check condition 2**: If condition 1 fails, is the subtotal ≥ CNY 200 (d) and includes a store-brand item (e)? 
  - **d = true**, **e = true** → Apply "CNY 20 off" promotion.
- **Check condition 3**: If conditions 1 and 2 fail, is the order placed on Saturday or Sunday (f)? 
  - **f = false** → Skip.
- **Default**: If all conditions fail, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order: app + store-brand item > subtotal + store-brand item > weekend placement.
- Ensure facts are used exactly once across conditions.
- Membership status (b) only affects "Double points" promotion if it is the first true condition.
- Current observations and environment feedback always override this skill.