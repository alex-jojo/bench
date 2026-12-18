# L1 Skill Library

## OD09-001

The reusable skill determines the promotion based on the following prioritized conditions:\
1. **If the order is placed on a weekend (f) and the subtotal is ≥ CNY 200 (d)**, apply **"Free shipping"**.\
2. **Else if the customer is a member (b) and placed via app (c)**, apply **"Double points"**.\
3. **Else if the order includes a store-brand item (e)**, apply **"No promotion"**.\
**Default**: **"No promotion"**.\

This rule aligns with the observed cases where the submitted "CNY 20 off" was incorrect. For example:\
- In the first and third orders, **f** (Saturday) and **d** (subtotal ≥200) are true, triggering **"Free shipping"**.\
- In the second order, none of the conditions are met, defaulting to **"No promotion"**.\
The skill prioritizes weekend/subtotal thresholds over membership/app usage, and store-brand items over other promotions.

## OD09-002

The skill is: If the merchandise subtotal is at least CNY 200 (d), then the promotion is "CNY 20 off". This rule is testable by checking whether the subtotal meets the threshold (d) and whether the promotion label aligns with "CNY 20 off" when the condition is true. The example's incorrect submission of "Double points" suggests that the correct promotion for d being true is "CNY 20 off". Rejection of "Double points" excludes that label, confirming the rule.

## OD09-003

The promotion applied is determined by the following priority rules:\
- If the merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**.\
- If the order includes a store-brand item (e) and the subtotal is less than CNY 200, apply **"Double points"**.\
- Otherwise, default to **"No promotion"**.\

This rule excludes "Free shipping" in all observed cases, as the conditions for that promotion (e.g., weekend orders or specific channel requirements) are not met. The testable condition is: **If d is true, apply "CNY 20 off"; else, if e is true, apply "Double points"; else, default to "No promotion."**

## OD09-004

A reusable skill that determines the correct promotion based on the conditions is:\
If the customer is a member (b) and ordered via the app (c), apply "Double points". Otherwise, if the order includes a store-brand item (e) or the subtotal is ≥200 (d), apply "CNY 20 off". If the order was placed on Saturday (f), apply "Free shipping". Otherwise, default to "No promotion".\

This rule aligns with the observed cases where "No promotion" was incorrect, as the correct promotions for the instances would be "Double points" (for app members), "CNY 20 off" (for store-brand or subtotal ≥200), or "Free shipping" (for Saturday orders). The skill prioritizes app membership first, then store-brand/subtotal thresholds, and finally Saturday placement.

## OD09-005

The reusable skill is determined by evaluating three ordered conditions in sequence. If any condition is met, the corresponding promotion is applied. If none are met, the default promotion ("No promotion") is selected. The conditions are structured to prioritize specific combinations of facts:

1. **First Condition**: If the order is placed on a Saturday (`f`) **and** the customer is a member (`b`), apply **CNY 20 off**.\
2. **Second Condition**: If the order includes a store-brand item (`e`) **and** the subtotal is at least CNY 200 (`d`), apply **CNY 20 off**.\
3. **Third Condition**: If the order is the customer's first order (`a`) **and** placed through the app (`c`), apply **CNY 20 off**.\

If none of these conditions are satisfied, the default promotion **"No promotion"** is applied.\

This rule ensures that promotions are prioritized based on the most specific and relevant criteria (e.g., Saturday membership discounts, store-brand item eligibility, and first-order app incentives), while avoiding overlaps or conflicts.

## OD09-006

The reusable skill is to apply **"Double points"** when either the order was placed through the app **and** includes a store-brand item, or the merchandise subtotal is at least CNY 200. This is derived from observing that in all correct cases, the promotion was triggered by these conditions, while the default ("No promotion") applies only when none of these conditions are met. The skill prioritizes these conditions in order, ensuring the first true condition determines the promotion.

**Testable condition:**\
If the order was placed through the app (`c`) **and** includes a store-brand item (`e`), or the merchandise subtotal is at least CNY 200 (`d`), then the promotion is **"Double points"**. Otherwise, check other conditions or default to "No promotion."\

This rule aligns with the observed patterns where the correct label was consistently "Double points" when either `c` and `e` were true or `d` was true, and excludes other promotions like "CNY 20 off" or "Free shipping" in these cases.
