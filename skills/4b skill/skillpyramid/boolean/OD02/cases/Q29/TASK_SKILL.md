# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions evaluated in sequence.

## Possible Strategies
Evaluate the three conditions in order of priority: first check if the order meets condition 1 (e.g., store-brand item), then condition 2 (e.g., Saturday or subtotal), and finally condition 3 (e.g., membership or app usage). Apply the first true condition's promotion; otherwise, use the default.

## Retrieved Lessons
- **OD-od02-h14**: If the order has a merchandise subtotal of at least CNY 200 (d) and includes a store-brand item (e), the promotion is "Double points".
- **OD-od02-h11**: If the order includes a store-brand item (e), the promotion is "Double points" (not "CNY 20 off").
- **OD-od02-h13**: If the order is a first order (a), the promotion is "Double points".
- **OD-od02-h03**: If the order includes a store-brand item (e), the promotion is "CNY 20 off".

## Execution Checklist
1. **Check condition 1**: Is the order a first order (a)? If true, apply "Double points".
2. **Check condition 2**: Is the order placed on Saturday/Sunday (f)? If true, apply "Free shipping".
3. **Check condition 3**: Is the merchandise subtotal at least CNY 200 (d)? If true, apply "CNY 20 off".
4. **Default**: If none of the conditions are met, apply "No promotion".

## Cautions
- Ambiguity in condition ordering may lead to conflicting promotions. Ensure conditions are evaluated strictly in the specified sequence.
- The correct promotion depends on the exact order of the three conditions, which is not explicitly defined in the task but inferred from examples.
- Always verify the order of conditions based on the problem's implicit structure (e.g., store-brand item checked first, then Saturday, then subtotal).

Current observations and environment feedback always override this skill.