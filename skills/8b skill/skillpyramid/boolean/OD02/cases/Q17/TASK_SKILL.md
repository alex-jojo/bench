# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions using a structured evaluation of facts.

## Possible Strategies
1. Check if the order contains a store-brand item (e) or was placed on a weekend (f).
2. If either e or f is true, apply "Free shipping".
3. If not, check if the subtotal meets the threshold (d) or the customer is a member (b).
4. If either d or b is true, apply "CNY 20 off".
5. If none of the above, check if it's a first order (a) and placed via app (c).
6. If both a and c are true, apply "Double points".
7. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **OD-od02-h12**: Prioritize "Free shipping" for store-brand items or weekend orders.
- **Promotion-CNY20off-Conditions**: Apply "CNY 20 off" if the customer is a member (b) or the subtotal meets the threshold (d).
- **OD-od02-h19**: Apply "Double points" for first-order app customers with membership.

## Execution Checklist
- **Check store-brand item (e) or weekend placement (f)**: If true, select "Free shipping".
- **Else, check member status (b) or subtotal (d)**: If true, select "CNY 20 off".
- **Else, check first order (a) and app placement (c)**: If both true, select "Double points".
- **Default to "No promotion"** if none of the conditions are met.

## Cautions
- Ensure conditions are evaluated in the specified order to avoid incorrect promotions.
- Verify that all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Avoid assuming "Free shipping" applies if other conditions (like d or b) are met, as they may override it.
- If feedback rules out a promotion, exclude it from further consideration.

Current observations and environment feedback always override this skill.