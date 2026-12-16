# L1 Skill Library

## OD06-001

The promotion applied is determined by evaluating the following conditions in order:\
1. If the order was placed on a Saturday or Sunday (f) **and** the subtotal is at least CNY 200 (d), then the promotion is **"Free shipping"**.\
2. If the order includes a store-brand item (e), then the promotion is **"CNY 20 off"**.\
3. If the customer has zero prior completed orders (a), then the promotion is **"Double points"**.\
If none of these conditions are met, the promotion is **"No promotion"**.\

This rule explains why the submitted label "CNY 20 off" was incorrect in all three cases:\
- In the first two cases, the weekend (f) and subtotal (d) conditions triggered **"Free shipping"** instead.\
- In the third case, the zero prior orders (a) condition triggered **"Double points"** instead.\

The skill is validated by prioritizing the weekend subtotal condition over the store-brand item and prior orders, ensuring the correct promotion is applied based on the first true condition.

## OD06-002

The reusable skill is that the promotion applied is **"CNY 20 off"** if the order includes a store-brand item (**e**) and is placed on a Saturday (**f**). This rule explains why the submitted label "Double points" was incorrect in both observations, as the correct promotion for the second observation (e and f true) is "CNY 20 off," and the first observation (e false) would default to another promotion (e.g., "No promotion" or "Free shipping"). The rule is testable by checking if **e AND f** are true.

**Skill:**\
If the order includes a store-brand item (e) **AND** is placed on a Saturday (f), the promotion is "CNY 20 off." Otherwise, evaluate other conditions. This rule aligns with the second observation's correct outcome and invalidates the submitted "Double points" label.

## OD06-003

The skill is: If the customer is a first-time order (a) and a member (b), then the promotion is "Double points". This rule explains why "Free shipping" was incorrectly submitted in all three cases, as the correct promotion in these scenarios is "Double points" based on the combination of a and b. The conditions for other promotions (like "CNY 20 off" or "Free shipping") are not met in these instances.

## OD06-004

The skill identifies promotions based on a prioritized evaluation of customer attributes and order details. If the customer is a Member (b) and the merchandise subtotal meets the threshold (d), the promotion is "Double points". If not, it checks for store-brand items (e) and weekend orders (f) for "Free shipping". If neither applies, it considers first-time customers (a) and app orders (c) for "CNY 20 off". If all conditions fail, the default "No promotion" is applied. This structure ensures the first true condition dictates the promotion, aligning with the observed incorrect submission for "No promotion" in cases where (b AND d) is satisfied.

## OD06-005

The skill is: If a customer is a first-time order (a) and a member (b), apply "Double points". This rule aligns with the example where a=1, b=member, and the correct label is "Double points", as the first condition (a and b) is satisfied. Other conditions (e and f) are irrelevant here since the first condition takes precedence. The rule excludes "CNY 20 off" and "Free shipping" in this case.

## OD06-006

The reusable skill is: **Apply "Free shipping" if the order includes a store-brand item (e) or the merchandise subtotal is at least CNY 200 (d), or the order was placed through the app (c).** This condition covers all six observations where "Free shipping" was correct, as each order met at least one of these criteria. The first true condition (e, d, or c) triggers the promotion, ensuring alignment with the observed outcomes.

## OD06-007

The skill is that if the order does not meet any of the three conditions (which include the merchandise subtotal being less than CNY 200, no store-brand items, and not placed on a weekend), then the promotion defaults to "No promotion". This is confirmed by all three cases where these conditions were false, leading to the correct label.

**Testable condition**: If the order has a merchandise subtotal below CNY 200, no store-brand items, and was not placed on a weekend, then "No promotion" is applied.

This rule aligns with the observations where all three instances failed to meet the promotion criteria, resulting in the default promotion.
