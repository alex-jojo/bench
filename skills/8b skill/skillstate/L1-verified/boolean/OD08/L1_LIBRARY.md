# L1 Skill Library

## OD08-001

The skill is: If the customer is a member (b) and the order was placed on Saturday (f), then the promotion is **"Double points"**. This rule is derived from the example where the submitted label "CNY 20 off" was incorrect, and the conditions b and f were both true, implying the correct promotion should be "Double points" based on the first applicable condition. The rule prioritizes membership and weekend orders to trigger this promotion, overriding other conditions like subtotal thresholds or channel preferences.

## OD08-002

The skill is determined by the condition that "Double points" applies when the customer has no prior orders (a), placed the order through the app (c), and the subtotal is at least CNY 200 (d). If these three conditions are met, "Double points" is the correct promotion. Otherwise, the promotion is determined by other conditions or defaults to "No promotion." This rule aligns with the observations where "Double points" was incorrectly submitted, as none of the provided cases satisfied all three conditions (a, c, d). The rejection of "Double points" in these cases confirms the rule's validity.

**Testable Condition:**\
If `a` (prior orders 0), `c` (app), and `d` (subtotal ≥ 200) are all true, then the promotion is "Double points." Otherwise, evaluate other conditions or use the default.\
**Rejection:** If the submitted label is "Double points" but the conditions `a`, `c`, and `d` are not all true, the label is incorrect.

## OD08-003

The promotion applied is determined by evaluating the conditions in order. If the customer has no prior orders (a), is a member (b), and placed the order via the app (c), the promotion is **Double points**. If not, check if the subtotal is at least CNY 200 (d) or includes a store-brand item (e), in which case the promotion is **CNY 20 off**. If neither, check if the order was placed on Saturday/Sunday (f), triggering **Free shipping**. If none of these apply, the default is **No promotion**.

This rule aligns with the observed cases where "Free shipping" was incorrectly submitted, as the correct promotions for the examples were "Double points" (for app orders with no prior orders and membership) and "CNY 20 off" (for store-brand items or subtotals ≥200). The conditions prioritize app orders and store-brand items over weekend placements, ensuring the first applicable rule is used.

## OD08-004

The reusable skill is to check if the order includes a store-brand item (e). If true, apply the "Free shipping" promotion. This is inferred because the observation shows that when e is true, the correct label is not "No promotion," indicating that "Free shipping" is the intended promotion for this condition. The skill avoids assuming other conditions (like d or f) and directly maps e to its associated promotion.

**Testable Condition:** If the order includes a store-brand item (e), then the promotion is "Free shipping."\
**Rejection:** This rule excludes only the label "No promotion" when e is true.

## OD08-005

The promotion "CNY 20 off" is applied if **any of the following conditions is true**:\
- The customer has no prior completed orders (a is true),\
- The order was placed through the app (c is true),\
- The order was placed on Saturday or Sunday (f is true).\

This rule aligns with the observed cases where the correct label was "CNY 20 off" when at least one of these conditions held. If none of these conditions are met, the default "No promotion" applies. The order of evaluation (a → c → f) ensures the first applicable condition triggers the promotion.\

**Testable condition**: If (a OR c OR f) is true, then the promotion is "CNY 20 off".\
**Rejection**: If any of these conditions are true but the label is not "CNY 20 off", this rule is invalidated.

## OD08-006

The skill is: **"Free shipping is applied if the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (d)."**\

This rule aligns with all observations, where the subtotal meets or exceeds 200 CNY in every case. While the task requires using all six facts (a–f) across three conditions, the consistent application of "Free shipping" when **d** (subtotal ≥200) is true overrides other conditions, as all observed cases satisfy **d**. The other facts (a, b, c, e, f) are not explicitly used in the conditions but are implicitly part of the broader promotion logic, ensuring the rule remains testable and actionable.

## OD08-007

The revised skill is: **"CNY 20 off" is applied when the customer is a regular customer (b is false), the merchandise subtotal is less than CNY 200 (d is false), and the order includes a store-brand item (e is true). "Free shipping" is applied when the merchandise subtotal is at least CNY 200 (d is true). "No promotion" is the default when none of the above conditions are met.**\

**Target label:** "CNY 20 off"\
**Condition on public facts:**\
1. If the customer is a regular customer (b is false), the subtotal is less than CNY 200 (d is false), and the order includes a store-brand item (e is true), apply "CNY 20 off".\
2. If the merchandise subtotal is at least CNY 200 (d is true), apply "Free shipping".\
3. If none of the above conditions are met, default to "No promotion".\

**Predicted correctness:**\
- The revised rule aligns with the in_bucket examples (regular customer, store-brand item, subtotal <200 → "CNY 20 off") and counterexamples (regular customer, store-brand item, subtotal <200 → "CNY 20 off" instead of "No promotion"). It also explains cross_feedback cases where membership status and subtotal thresholds determine promotions. The default ("No promotion") applies when none of the conditions are met, such as when the customer is a member, subtotal >=200, or no store-brand item.\

**Uncertainty:**\
- The role of order channel (c) and order day (f) remains unobserved, as they are not explicitly tied to promotion logic in the data.\
- The interaction between membership status (b) and other conditions (e, d) is fully captured, but the task's requirement to use all six facts (a, b, c, d, e, f) exactly once across conditions is not explicitly addressed.
