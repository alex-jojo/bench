# L1 Skill Library

## OD01-001

The correct promotion for orders including a store-brand item (e) is "Free shipping". This is determined by evaluating the first true condition in the ordered sequence, where the presence of a store-brand item (e) triggers the "Free shipping" promotion. All observed instances with e true had "CNY 20 off" incorrectly submitted, confirming "Free shipping" as the valid promotion.

**Skill:**\
If the order includes a store-brand item (e), then the promotion is "Free shipping". This condition overrides other promotions when true, as it is the first applicable rule in the ordered evaluation.

## OD01-002

The skill is: If the order was placed on Saturday (f is true), then the promotion applied is "Free shipping". This rule is supported by the observation where the customer ordered on Saturday, and the correct promotion was not "Double points", implying "Free shipping" was the valid option. The condition f (Saturday) directly triggers the promotion, as the other relevant facts (a, d, e) were false, leaving f as the first true condition. The skill rejects "Double points" in this context, aligning with the observed outcome.

## OD01-003

The promotion "Free shipping" is not applicable when the order is placed through the app (c true) or when the subtotal is below CNY 200 (d false). A testable condition is: **"Free shipping" is only applicable if the order is not placed through the app (c false) and the subtotal is at least CNY 200 (d true), and the order is on a weekend (f true)**. If any of these conditions are unmet, "Free shipping" is invalid. This aligns with the observations where both cases had c true or d false, making "Free shipping" incorrect.

## OD01-004

**Skill:** If the customer is a member (b), placed the order via the app (c), and the order was placed on Saturday or Sunday (f), then the promotion applied is "Double points."\

**Testable Condition:**\
When the three conditions **b (Membership status is "Member")**, **c (Order placed through the app)**, and **f (Order day is Saturday or Sunday)** are all true, the promotion is **"Double points"**. This rule avoids the incorrect "No promotion" label observed in the examples, as both cases satisfied these conditions but were incorrectly labeled. The presence of a store-brand item (e) or subtotal (d) is irrelevant here, as the shared factors (b, c, f) consistently override the default.\

**Rationale:**\
The two examples both had **b, c, and f** true, yet the correct promotion was not "No promotion." Since the default (No promotion) was invalidated, the skill prioritizes "Double points" for members ordering via the app on weekends. This aligns with the observed feedback, as the submitted "No promotion" was incorrect. The rule is generalizable and avoids overfitting to the examples by focusing on the shared conditions.

## OD01-005

The promotion "CNY 20 off" is applied when **any of the following conditions are met**:\
- The order is the customer's first order (**a**),\
- The order includes a store-brand item (**e**),\
- The order was placed on Saturday or Sunday (**f**),\
- The merchandise subtotal is at least CNY 200 (**d**),\
- The customer is a member (**b**), or\
- The order was placed through the app (**c**).\

This skill is derived from the observation that all six cases where the label "CNY 20 off" was correct satisfied at least one of these conditions. The conditions are evaluated in order, and the first true condition triggers the promotion. If none apply, the default ("No promotion") is used, but this scenario is not observed in the provided data.\

**Testable Condition**:\
If **(a OR e OR f) OR d OR (b OR c)** is true, then the promotion is **"CNY 20 off"**.

## OD01-006

The reusable skill determines the promotion as **"Double points"** when **any of the following conditions is met**:\
- The customer has **zero prior completed orders** (a),\
- The customer is a **member** (b),\
- The order was placed through the **app** (c).\

This rule prioritizes the first true condition in the order of evaluation (a → b → c). The promotion applies if any of these facts are true, ensuring coverage across all observed cases where "Double points" was correctly applied. Other conditions (d, e, f) are irrelevant to this specific promotion rule.

## OD01-007

The skill is: If the order was placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), then apply "Free shipping". This rule prioritizes app-based orders with sufficient subtotal over other conditions, aligning with the observed case where these two factors triggered the promotion. Counterexamples would require instances where app orders or subtotals ≥200 fail to activate "Free shipping" despite meeting these conditions.
