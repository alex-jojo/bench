# L1 Skill Library

## OD01-001

**Revised Skill:**\
The correct promotion for an order is determined by the first true condition in the ordered sequence of conditions. The three conditions are:\
1. **f** (order placed on Saturday/Sunday) → "Double points".\
2. **d** (merchandise subtotal ≥ CNY 200) → "CNY 20 off".\
3. **e** (store-brand item) → "Free shipping".\
If none of the conditions are met, the default is "No promotion".\

**Target Label:** "Double points"\
**Condition on Public Facts:** If the order was placed on Saturday or Sunday (f), the promotion is "Double points".\
**Predicted Correctness:** True (cross_feedback confirms "Double points" is correct in cases where f is true, even if other conditions like e or d are also met).\

**Uncertainty:** The exact ordering of conditions (f, d, e) remains uncertain due to conflicting examples where store-brand items (e) and subtotals ≥ CNY 200 (d) were associated with "Double points" (f) or "CNY 20 off" (d). The rule does not account for cases where multiple conditions overlap, leaving some scenarios unobserved.

## OD01-002

The revised skill identifies the promotion based on the following conditions:\
**Target label**: "Free shipping"\
**Condition**: If the order was placed on Saturday (**f**), the promotion is "Free shipping". If the merchandise subtotal is at least CNY 200 (**d**) **or** the order includes a store-brand item (**e**), the promotion is "CNY 20 off". If none of these conditions are met, the default is "No promotion".\

**Predicted correctness**:\
- For the in_bucket record: The order was placed on Saturday (**f** is true), so "Free shipping" applies. The submitted label "Double points" is incorrect.\
- For cross_feedback records: The promotion "Free shipping" is consistently applied when **f** is true, overriding **d** and **e**. "CNY 20 off" applies only when **d** or **e** is true and **f** is false. "Double points" applies when **a** (first order) is true, but this remains unobserved in cases where **f** is true.\

**Uncertainty**:\
- Cases where **f** is true but **a**, **d**, or **e** are also true remain unobserved, as the priority of **f** over other conditions is critical but not fully validated.\
- Cases where **a** is true (first order) and **f** is false are unobserved, as the default "No promotion" may not align with all scenarios.\

This revised rule prioritizes **f** (Saturday) to ensure "Free shipping" is applied when applicable, while "CNY 20 off" and "Double points" are conditionally triggered based on **d**, **e**, and **a**. The default "No promotion" is used only when none of the conditions are met.

## OD01-003

The promotion "Free shipping" is not applicable when the order is placed through the app (c true) or when the subtotal is below CNY 200 (d false). A testable condition is: **"Free shipping" is only applicable if the order is not placed through the app (c false) and the subtotal is at least CNY 200 (d true), and the order is on a weekend (f true)**. If any of these conditions are unmet, "Free shipping" is invalid. This aligns with the observations where both cases had c true or d false, making "Free shipping" incorrect.

## OD01-004

**Revised Skill:**\
The promotion applied is **"Double points"** if the customer is a member (**b**). If the merchandise subtotal is at least CNY 200 (**d**), the promotion is **"CNY 20 off"**. If the order is placed on a weekend (**f**) and the customer is not a member, the promotion is **"CNY 20 off"** or **"Free shipping"** depending on the subtotal and other factors.\

**Target Label:**\
**"Double points"**\

**Condition:**\
If the customer is a member (**b**), then the promotion is **"Double points"**.\

**Predicted Correctness:**\
True (the rule aligns with the cross_feedback examples where members received "Double points" regardless of other conditions).\

**Uncertainty:**\
The exact conditions for "CNY 20 off" and "Free shipping" remain unclear due to conflicting examples (e.g., store-brand items, subtotal thresholds, and weekend orders). The rule prioritizes **"Double points"** for members and **"CNY 20 off"** for subtotals ≥ CNY 200, but further data is needed to resolve ambiguities.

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

The revised skill determines the promotion based on the following conditions, prioritizing the order of evaluation:\

1. **"Double points"** applies if the customer has zero prior completed orders (a), is a member (b), or placed the order through the app (c).\
2. **"Free shipping"** applies if the order was placed on Saturday or Sunday (f) **and** the subtotal is at least CNY 200 (d).\
3. **"CNY 20 off"** applies if the subtotal is at least CNY 200 (d).\
4. **"No promotion"** is the default if none of the above conditions are met.\

**Target Label**: "Double points"\
**Condition**: If **a**, **b**, or **c** is true (regardless of d).\
**Predicted Correctness**: True (for in_bucket cases where a, b, or c is true).\

**Uncertainty**: The interaction between **d** (subtotal ≥200) and other conditions (e.g., store-brand items, days) remains unobserved. The cross_feedback examples suggest that **a**, **b**, or **c** override **d** in some cases, but the in_bucket examples show exceptions where **d** is true and "Double points" still applies. This inconsistency leaves the exact priority of conditions unresolved.\

The revised rule prioritizes "Double points" for new members, first-time customers, or app users, even when the subtotal meets the threshold for other promotions. This aligns with the in_bucket examples where "Double points" was correctly applied despite higher subtotals. However, the exact relationship between **d** and other conditions remains ambiguous due to conflicting evidence.

## OD01-007

The skill is: If the order was placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), then apply "Free shipping". This rule prioritizes app-based orders with sufficient subtotal over other conditions, aligning with the observed case where these two factors triggered the promotion. Counterexamples would require instances where app orders or subtotals ≥200 fail to activate "Free shipping" despite meeting these conditions.
