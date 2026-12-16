# L1 Skill Library

## OD04-001

The skill is to apply "Double points" when the customer has no prior completed orders (a). This condition is prioritized over other promotions, ensuring it overrides "CNY 20 off" in cases where a is true. The testable condition is: **If the customer's first order (a) is true, the promotion is "Double points"**. This explains why both observations, where a is true, had "CNY 20 off" incorrectly labeled, as the correct promotion is "Double points" for first-time orders.

## OD04-002

The skill is: If the order includes a store-brand item (e) and is placed on a weekend (f), then apply "Free shipping". Otherwise, if the order is placed through the app (c) and the subtotal is at least CNY 200 (d), apply "CNY 20 off". If the customer is a member (b) and it's their first order (a), apply "Double points". If none of these conditions are met, default to "No promotion".\

**Testable condition**: When the order includes a store-brand item (e) and is placed on a weekend (f), the promotion is "Free shipping". This rule is validated by the example where both e and f are true, but the submitted label "Double points" was incorrect, confirming that "Free shipping" is the correct promotion in this scenario. Other conditions (e.g., d and c, or b and a) are prioritized only if the first condition fails.

## OD04-003

The skill is to evaluate the three conditions in order: first, check if the customer is a member (b). If true, apply "Double points". If not, check if the order was placed through the app (c). If true, apply "CNY 20 off". If neither, check if the subtotal meets the threshold (d). If true, apply "Free shipping". If none of these conditions are met, default to "No promotion". This rule aligns with the example, where the submitted label "Free shipping" was incorrect because none of the three conditions (b, c, d) were true, leading to the default "No promotion".

## OD04-004

The correct promotion is determined by evaluating the conditions in order: first, if the subtotal is ≥200 (d), apply "Free shipping"; if not, check if the order includes a store-brand item (e), apply "CNY 20 off"; if not, check if the order was placed on Saturday/Sunday (f), apply "Double points"; otherwise, default to "No promotion". This rule aligns with the observed cases where submissions of "No promotion" were incorrect, indicating that the actual promotion was triggered by one of the three conditions.

**Skill:** If the order meets **d** (subtotal ≥200), apply **"Free shipping"**. Else, if **e** (store-brand item), apply **"CNY 20 off"**. Else, if **f** (Saturday/Sunday), apply **"Double points"**. Otherwise, **"No promotion"**.

This rule excludes "No promotion" for cases where any of d, e, or f are true, as evidenced by the incorrect submissions in the dataset.

## OD04-005

The reusable skill is: **If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (d), then apply "CNY 20 off"**. This rule is supported by the example where the customer met condition d (subtotal ≥200) and the correct promotion was "CNY 20 off". The rule prioritizes d as the first true condition, ensuring consistency with the observed outcome. Other conditions (e.g., store-brand items, weekend orders) would override this only if they are explicitly true in other cases.

## OD04-006

The promotion is "Double points" if the customer is a first-time customer (a), a member (b), or has a store-brand item (e), and the first of these conditions is met.

**Skill:**\
If any of the following is true in order: (a) the customer has zero prior orders, (b) the customer is a member, or (e) the order includes a store-brand item, then apply "Double points". Otherwise, default to "No promotion". This rule aligns with all observed cases where "Double points" was correct, as it prioritizes membership status (b) and store-brand items (e) over other conditions.

## OD04-007

The reusable skill is: If the customer's first order (a) and placed through the app (c), then apply "Free shipping". This condition is triggered when both the customer has no prior orders and the order was placed via the app, leading to the "Free shipping" promotion. The example observation aligns with this rule, as the customer met both conditions (a and c), resulting in the correct label "Free shipping". This skill is testable and generalizable, as it directly maps the combination of facts a and c to the promotion "Free shipping".

## OD04-008

The skill is: If the order is placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), then the correct promotion is "No promotion". This rule aligns with all three cases where "No promotion" was correct, as each instance met both conditions (c and d). Other factors like membership status (b), store-brand items (e), or order day (f) did not override this outcome. The rule is testable and consistent across the provided observations.
