# L1 Skill Library

## OD11-001

The promotion applied is **"Double points"** when the customer is a first-time order (a) and a member (b). This rule aligns with the observation where the submitted label "CNY 20 off" was incorrect, as the correct promotion for that case (a and b true) is "Double points". The conditions prioritize a and b as the first-check criteria, ensuring this rule is triggered before other promotions.

**Skill:**\
If the customer is a first-time order (a) and a member (b), the promotion is **"Double points"**. Otherwise, evaluate subsequent conditions (e.g., app channel and subtotal for "CNY 20 off", or store-brand and weekend for "Free shipping"). Default to "No promotion" if none apply.\
**Rejection:**\
The label "CNY 20 off" is excluded for cases where a and b are true, as the correct promotion is "Double points".

## OD11-002

The correct promotion for the given observations is determined by evaluating conditions in a specific order. The reusable skill is:\
**If the merchandise subtotal is at least CNY 200 and includes a store-brand item (d AND e), apply "CNY 20 off". If the order was placed on Saturday/Sunday and through the app (f AND c), apply "Free shipping". If the customer has no prior orders and is a member (a AND b), apply "Double points". Otherwise, apply "No promotion".**\

This rule aligns with the observations where "Double points" was submitted but incorrect. The conditions (d AND e) and (f AND c) are prioritized over (a AND b), ensuring promotions like "CNY 20 off" or "Free shipping" are applied when applicable. The default "No promotion" covers cases where none of the conditions are met.

## OD11-003

The skill is: **"Free shipping" is applied if the order was placed through the app (c) and the merchandise subtotal is at least CNY 200 (d). If neither condition is met, the promotion defaults to "No promotion."**\

This rule aligns with the observed cases where "Free shipping" was incorrectly submitted. Both instances lacked either the app channel (c) or the subtotal threshold (d), so the default "No promotion" would apply. The skill explicitly rejects "Free shipping" when these conditions are unmet, ensuring the correct label is determined by the first applicable condition.

## OD11-004

The skill is triggered when an order includes a store-brand item (e) and was placed on Saturday (f), applying "CNY 20 off". This condition uses facts e and f, which are both true in the examples, overriding the default "No promotion". The other facts (a, b, c, d) are used in alternative conditions but do not apply here. The rejection of "No promotion" confirms this rule.

**Testable condition**: If the order includes a store-brand item (e) and was placed on Saturday (f), then the promotion is "CNY 20 off". This condition is evaluated before other rules and excludes "No promotion" as the correct label.

## OD11-005

The promotion "CNY 20 off" is applied when the merchandise subtotal before discounts and excluding shipping is at least CNY 200. This condition (fact d) is the first true condition in both observations, triggering the promotion regardless of other factors like store-brand items or order days. The skill is validated by the consistent application of "CNY 20 off" in scenarios where the subtotal meets the threshold, even when other conditions (e.g., store-brand items) are absent. The rule is testable and aligns with the observed outcomes.

**Skill:** If the merchandise subtotal before discounts and excluding shipping is at least CNY 200, apply "CNY 20 off".

## OD11-006

The skill determines that "No promotion" is applied when none of the following conditions are met:\
- **Double points**: Prior orders are 0 (**a**) and the customer is a member (**b**).\
- **CNY 20 off**: Order placed via the app (**c**) and subtotal ≥ CNY 200 (**d**).\
- **Free shipping**: Store-brand item (**e**) and order placed on Saturday/Sunday (**f**).\

If all three conditions are false, the default is **"No promotion"**. This aligns with cases where no qualifying combinations of facts trigger a promotion.\

**Testable condition**:\
If **a** (prior orders 0), **b** (membership is Member), **c** (app), **d** (subtotal ≥ 200), **e** (store-brand), or **f** (Saturday/Sunday) are all false, then **"No promotion"** is applied.\

This rule excludes "No promotion" only when any of the three conditions are true, ensuring consistency with observed outcomes.
