# L1 Skill Library

## OD10-001

The skill is: If the customer is a first-time order (a) and placed via app (c), the promotion is "Double points". Otherwise, check if the order includes a store-brand item (e) or the subtotal is ≥200 (d). If neither, default to "No promotion".

**Testable condition:**\
If `a` (first order) and `c` (app) are true, then the promotion is **"Double points"**. This aligns with the observations where both cases had `a=1` and `c=1`, but the submitted label "CNY 20 off" was incorrect. The correct promotion in these cases would be "Double points", as the conditions for "CNY 20 off" (e.g., `d` or `e`) were not met. The default "No promotion" only applies if all three conditions fail.

## OD10-002

The promotion applied is determined by the order day and subtotal. If the order is placed on Saturday or Sunday, "Free shipping" is applied. If the subtotal is at least CNY 200, "CNY 20 off" is applied. Otherwise, "No promotion" is the default. "Double points" is not triggered in these cases.\

**Skill:**\
If the order is placed on a Saturday or Sunday (f) and does not meet the subtotal condition (d), apply "Free shipping". If the subtotal is ≥ CNY 200 (d) and the order is not on a weekend (f), apply "CNY 20 off". Otherwise, default to "No promotion". This rule excludes "Double points" as the correct label in the observed cases.

## OD10-003

The skill is: "Free shipping is applied if the order is placed on a weekend (Saturday or Sunday) and the merchandise subtotal before discounts and shipping is at least CNY 200." In the given examples, neither condition (f and d) is satisfied, so "Free shipping" is not the correct promotion. This rule aligns with the observed incorrect labels, as the conditions for "Free shipping" are not met in both cases.

## OD10-004

The correct promotion is determined by the first true condition in the ordered list of three conditions. The three conditions are evaluated in sequence:\
1. **(a AND b)**: If the customer has no prior orders and is a member, apply **Double points**.\
2. **(d OR f)**: If the subtotal is ≥CNY 200 or the order was placed on Saturday/Sunday, apply **Free shipping**.\
3. **(e)**: If the order includes a store-brand item, apply **CNY 20 off**.\
If none of the three conditions are met, the default is **No promotion**.\

In the provided examples, the submitted label "No promotion" was incorrect because the first condition (a AND b) or the second condition (d OR f) was met, triggering a valid promotion. This skill explains why the correct label differs from the submitted one.

## OD10-005

The promotion "CNY 20 off" is applied when the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d). This condition overrides other promotions because it is evaluated first in the ordered conditions. The presence of these two facts ensures the discount is triggered regardless of other factors like membership status or order channel.

**Skill:** If the order includes a store-brand item (e) and the merchandise subtotal is ≥ CNY 200 (d), apply "CNY 20 off". This rule is validated by the examples where both conditions are met, and the promotion is correctly applied. Other conditions (like membership or order day) do not affect this outcome.

## OD10-006

The skill identifies that "No promotion" is applied when **none of the three conditions** (which are combinations of the facts) are met. The key pattern is that in all correct "No promotion" cases, **the order does not meet any of the promotion-triggering criteria**. Based on the data, the three conditions likely involve **store-brand items (e)**, **subtotal ≥ CNY 200 (d)**, and **weekend orders (f)**. If any of these are true, a promotion applies. If all are false, the default "No promotion" is correct.

**Testable condition**:\
If the order **does not include a store-brand item (e is false)**, **subtotal is below CNY 200 (d is false)**, and **is not placed on a weekend (f is false)**, then "No promotion" is the correct label.\

This aligns with all observations where "No promotion" was correct, as these cases consistently lack the conditions that would trigger a promotion.
