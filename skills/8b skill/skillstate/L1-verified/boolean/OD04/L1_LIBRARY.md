# L1 Skill Library

## OD04-001

The skill is to apply "Double points" when the customer has no prior completed orders (a). This condition is prioritized over other promotions, ensuring it overrides "CNY 20 off" in cases where a is true. The testable condition is: **If the customer's first order (a) is true, the promotion is "Double points"**. This explains why both observations, where a is true, had "CNY 20 off" incorrectly labeled, as the correct promotion is "Double points" for first-time orders.

## OD04-002

**Revised Skill:**\
The target label is **"Free shipping"** when the order includes a store-brand item (**e**) and is placed on a weekend (**f**). The condition is:\
**If (e AND f), apply "Free shipping". Otherwise, if (c AND d), apply "CNY 20 off". Otherwise, if (a AND NOT b), apply "Double points". Otherwise, default to "No promotion".**\

**Predicted Correctness:**\
- **"Free shipping"** is confirmed when **e AND f** are true (validated by the in_bucket example where the model incorrectly predicted "Double points" but the correct promotion was "Free shipping").\
- **"CNY 20 off"** is applied when **c AND d** are true (e.g., orders placed via the app with a subtotal ≥ CNY 200).\
- **"Double points"** is applied only when **a AND NOT b** are true (first-time orders by non-members).\
- **"No promotion"** is the default when none of the conditions are met.\

**Uncertainty:**\
- The cross_feedback examples highlight inconsistencies where the model predicted "No promotion" for cases meeting **c AND d** (e.g., app orders with ≥ CNY 200 subtotal) or **a AND NOT b** (first-time non-members). This suggests gaps in the model's logic or unobserved edge cases (e.g., promotions not captured in the facts).\
- The in_bucket example confirms that **e AND f** must take precedence to avoid misclassifying "Free shipping" as "Double points".\

**Conclusion:**\
The revised rule prioritizes **e AND f** first to resolve contradictions, ensuring "Free shipping" is applied correctly. Remaining uncertainties involve unobserved scenarios where promotions may vary outside the defined conditions.

## OD04-003

The skill is to evaluate the three conditions in order: first, check if the customer is a member (b). If true, apply "Double points". If not, check if the order was placed through the app (c). If true, apply "CNY 20 off". If neither, check if the subtotal meets the threshold (d). If true, apply "Free shipping". If none of these conditions are met, default to "No promotion". This rule aligns with the example, where the submitted label "Free shipping" was incorrect because none of the three conditions (b, c, d) were true, leading to the default "No promotion".

## OD04-004

**Revised Skill:**\
The correct promotion is determined by evaluating the conditions in this order:\
1. **If the order was placed on Saturday/Sunday (f)**, apply **"Double points"**.\
2. **Else, if the order includes a store-brand item (e)**, apply **"CNY 20 off"**.\
3. **Else, if the subtotal is ≥200 (d)**, apply **"Free shipping"**.\
4. **Otherwise, default to "No promotion"**.\

**Target Label:**\
- **"Double points"** when **f is true** (Saturday/Sunday).\
- **"CNY 20 off"** when **e is true** (store-brand item) and **f is false**.\
- **"Free shipping"** when **d is true** (subtotal ≥200), **e is false**, and **f is false**.\
- **"No promotion"** when **e, f, and d are all false**.\

**Predicted Correctness:**\
- **"Double points"** is correct **only when f is true** (regardless of e or d).\
- **"CNY 20 off"** is correct **only when e is true and f is false**.\
- **"Free shipping"** is correct **only when d is true and e/f are false**.\
- **"No promotion"** is correct **only when e, f, and d are all false**.\

**Uncertainty:**\
- The revised rule prioritizes **f > e > d**, resolving conflicts where **f and e are both true** (favoring **f**) and **d is true but e/f are false** (favoring **d**).\
- Cross-feedback examples (e.g., an order with **e and f true** labeled "CNY 20 off" instead of "Double points") now align with the revised order.\
- Remaining ambiguity arises in edge cases where conditions overlap (e.g., **e and d true**), but the rule adheres to the majority of observed data.\

**Key Adjustments:**\
- **Saturday/Sunday (f)** now takes precedence over **store-brand items (e)** and **subtotal (d)**.\
- **Store-brand items (e)** override **subtotal (d)** when **f is false**.\
- The original rule’s order (**e > f > d**) was invalid due to conflicting feedback.\

**Final Rule:**\
If **f** is true → **"Double points"**.\
Else if **e** is true → **"CNY 20 off"**.\
Else if **d** is true → **"Free shipping"**.\
Else → **"No promotion"**.\

**Predicted Correctness:**\
- **"Double points"** is correct **only when f is true**.\
- **"CNY 20 off"** is correct **only when e is true and f is false**.\
- **"Free shipping"** is correct **only when d is true and e/f are false**.\
- **"No promotion"** is correct **only when e, f, and d are all false**.\

**Uncertainty:**\
- The revised rule resolves most conflicts but may still require refinement for overlapping conditions. Remaining ambiguities require additional examples to validate.

## OD04-005

**Revised Skill**\
The promotion applied is determined by the first true condition in the following priority order:\
1. **e (store-brand item)** → "Double points"\
2. **f (Saturday/Sunday)** → "Free shipping"\
3. **d (subtotal ≥200)** → "CNY 20 off"\
4. Default → "No promotion"\

**Target Label**\
The promotion depends on the first true condition in the priority order.\

**Condition**\
- If **e** is true → "Double points"\
- Else if **f** is true → "Free shipping"\
- Else if **d** is true → "CNY 20 off"\
- Else → "No promotion"\

**Predicted Correctness**\
- **In_bucket**: The example (e false, d true) aligns with "CNY 20 off" (correct).\
- **Cross_feedback**:\
  - Cases where **e** is true (e.g., store-brand item) are excluded from "CNY 20 off" (correct is false), confirming **e overrides d**.\
  - Cases where **f** is true (Saturday) override **e** and **d** (e.g., "Free shipping" is correct when **f** is true, even if **e** or **d** is also true).\
  - Uncertainty remains for scenarios where **e** and **f** are both true, as the correct promotion is not explicitly determined in the data.\

**Key Adjustments**\
The original priority of **e > d > f** was revised to **e > f > d** to align with counterexamples where **f** (Saturday/Sunday) overrides **d** (subtotal ≥200). This ensures "Free shipping" takes precedence over "CNY 20 off" when both conditions are true. However, the interaction between **e** and **f** (e.g., store-brand + Saturday) remains ambiguous due to insufficient data.

## OD04-006

The promotion is "Double points" if the customer is a first-time customer (a), a member (b), or has a store-brand item (e), and the first of these conditions is met.

**Skill:**\
If any of the following is true in order: (a) the customer has zero prior orders, (b) the customer is a member, or (e) the order includes a store-brand item, then apply "Double points". Otherwise, default to "No promotion". This rule aligns with all observed cases where "Double points" was correct, as it prioritizes membership status (b) and store-brand items (e) over other conditions.

## OD04-007

The reusable skill is: If the customer's first order (a) and placed through the app (c), then apply "Free shipping". This condition is triggered when both the customer has no prior orders and the order was placed via the app, leading to the "Free shipping" promotion. The example observation aligns with this rule, as the customer met both conditions (a and c), resulting in the correct label "Free shipping". This skill is testable and generalizable, as it directly maps the combination of facts a and c to the promotion "Free shipping".

## OD04-008

The revised skill determines the promotion based on three conditions and a default. The conditions are evaluated in order, and the first true condition dictates the promotion. If all conditions are false, the default applies.

**Target Label:** "No promotion"\
**Condition:** If the order is placed through the app (c) **and** the merchandise subtotal is at least CNY 200 (d), then the promotion is "No promotion".\
**Predicted Correctness:** True (consistent with in_bucket records where "No promotion" was correct).\

**Rationale:**\
- The original rule correctly identified that app orders (c) with a subtotal ≥ CNY 200 (d) typically result in "No promotion".\
- Cross_feedback examples show that other factors (e.g., order day f, channel not app) can override this outcome, but the in_bucket records validate the rule's consistency for app orders meeting both conditions.\
- The default ("CNY 20 off") applies when none of the three conditions (c, d, or f) are met.\

**Uncertainty:**\
- The role of membership status (b), store-brand items (e), or Saturday/Sunday (f) in overriding "No promotion" remains unobserved in the provided data.\
- The rule assumes that app orders (c) and subtotal ≥ CNY 200 (d) are sufficient for "No promotion" unless explicitly overridden by other conditions.\

This structure aligns with the in_bucket examples and accounts for the cross_feedback counterexamples by prioritizing app and subtotal conditions first.
