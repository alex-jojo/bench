# L1 Skill Library

## OD07-001

The promotion applied is "No promotion" when the customer has no prior orders (a is false), is not a member (b is false), and did not place the order through the app (c is false). This rule aligns with the observation where all three conditions were false, leading to the default promotion. The skill is: **If a, b, and c are all false, then the promotion is "No promotion".** This condition is testable using the public facts a-f and the submitted label's correctness.

## OD07-002

The reusable skill is: **"Double points" is not applied if the order includes a store-brand item (e) or has a subtotal of at least CNY 200 (d)."**\

This rule explains why the submitted label "Double points" was incorrect in all four observations. In each case, either **e** (store-brand item) or **d** (subtotal ≥ CNY 200) was true, which excludes "Double points" and aligns with the observed feedback that the label was incorrect. The correct promotion in these scenarios would instead be "CNY 20 off" (triggered by **d** or **e**), as these conditions are prioritized in the evaluation order. This skill rejects "Double points" when **e** or **d** is true, ensuring consistency with the historical feedback.

## OD07-003

The skill is: If the customer is a member (b) and the order was placed on Saturday (f), then the promotion is "Double points". This rule is supported by the observation where the customer meets both conditions (b and f) but the incorrect label "Free shipping" was submitted, implying the correct promotion must align with another condition. The default "No promotion" is excluded here, as the conditions for "Double points" are met.

## OD07-004

The reusable skill is determined by evaluating the following conditions in order, with the first true condition dictating the promotion. If none apply, the default "No promotion" is used.

**Conditions and Mapping:**
1. **If the order includes a store-brand item (e):** Apply "Double points".
2. **If the merchandise subtotal is at least CNY 200 (d):** Apply "CNY 20 off".
3. **If the order was placed on Saturday/Sunday (f) and via the app (c):** Apply "Free shipping".

**Default:** If all conditions are false, apply "No promotion".

This rule aligns with the observed data: the second input (Saturday, no store-brand, subtotal <200, app) triggers the default "No promotion", while the first input (subtotal ≥200) triggers "CNY 20 off". Other conditions (e.g., membership, prior orders) are not directly used in this specific rule but may influence other promotions in different scenarios.

## OD07-005

The reusable skill is to apply "CNY 20 off" if **any of the following conditions** are met:\
1. The customer is a first-time order (a) and a member (b), **or**\
2. The order was placed via the app (c) **or** the subtotal is at least CNY 200 (d), **or**\
3. The order includes a store-brand item (e) **or** was placed on Saturday/Sunday (f).\

If none of these conditions are true, the default is "No promotion". This rule aligns with all correct observations where "CNY 20 off" was applied when at least one condition was satisfied, and "No promotion" when all conditions failed.

## OD07-006

The reusable skill is: **If a customer has no prior orders (a), is a member (b), and the merchandise subtotal is at least CNY 200 (d), then "Double points" is applied, regardless of other conditions.**\

This rule is supported by the two observations where all three conditions (a, b, d) are true, and the promotion "Double points" is consistently applied. While the presence of Saturday (f) and store-brand items (e) varies, the promotion remains the same, indicating these factors are not required for the rule. The skill prioritizes a, b, and d as the critical conditions for triggering "Double points."

## OD07-007

The reusable skill is: "Free shipping" is applied if the customer is a member (b). This is supported by both observations, where the correct label "Free shipping" corresponds to the customer's membership status being "Member" (b is true in both cases). The conditions are ordered such that b is checked first, and if true, it directly triggers the promotion, overriding other potential conditions (d or e). This rule aligns with the observed outcomes, as both instances where b is true result in "Free shipping" being correctly applied.

## OD07-008

The skill is: If the customer has no prior orders (a is false), is not a member (b is false), and ordered on a weekday (f is false), then the promotion is "No promotion". This rule aligns with the observation where all three conditions were unmet, leading to the default label being correct.
