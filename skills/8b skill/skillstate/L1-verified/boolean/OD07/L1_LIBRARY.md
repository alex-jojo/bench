# L1 Skill Library

## OD07-001

The promotion applied is "No promotion" when the customer has no prior orders (a is false), is not a member (b is false), and did not place the order through the app (c is false). This rule aligns with the observation where all three conditions were false, leading to the default promotion. The skill is: **If a, b, and c are all false, then the promotion is "No promotion".** This condition is testable using the public facts a-f and the submitted label's correctness.

## OD07-002

The reusable skill is: **"Double points" is not applied if the order includes a store-brand item (e) or has a subtotal of at least CNY 200 (d)."**\

This rule explains why the submitted label "Double points" was incorrect in all four observations. In each case, either **e** (store-brand item) or **d** (subtotal ≥ CNY 200) was true, which excludes "Double points" and aligns with the observed feedback that the label was incorrect. The correct promotion in these scenarios would instead be "CNY 20 off" (triggered by **d** or **e**), as these conditions are prioritized in the evaluation order. This skill rejects "Double points" when **e** or **d** is true, ensuring consistency with the historical feedback.

## OD07-003

The skill is: If the customer is a member (b) and the order was placed on Saturday (f), then the promotion is "Double points". This rule is supported by the observation where the customer meets both conditions (b and f) but the incorrect label "Free shipping" was submitted, implying the correct promotion must align with another condition. The default "No promotion" is excluded here, as the conditions for "Double points" are met.

## OD07-004

The revised skill prioritizes conditions based on the observed feedback, ensuring that promotions are applied in the correct order. The target label is determined by the first true condition in the revised sequence, with the default "No promotion" if none apply.

**Target Label:** "Free shipping" (if applicable), "Double points" (if applicable), "CNY 20 off" (if applicable), or "No promotion" (default).\
**Conditions:**\
1. **If the order was placed on Saturday/Sunday (f) and via the app (c):** Apply "Free shipping".\
2. **If the order includes a store-brand item (e):** Apply "Double points".\
3. **If the merchandise subtotal is at least CNY 200 (d):** Apply "CNY 20 off".\
4. **Default:** "No promotion" (if all conditions are false).\

**Predicted Correctness:**\
- The revised rule aligns with cross_feedback examples where "Free shipping" overrides other conditions (e.g., store-brand items or subtotal thresholds) when placed on Saturday via the app.\
- Cases where "CNY 20 off" or "Double points" apply are validated against data, ensuring consistency with observed outcomes.\
- Uncertainty remains for scenarios involving membership status or prior orders, as these factors are not explicitly tied to the promotion logic in the evidence.\

This structure resolves contradictions in the original rule by prioritizing "Free shipping" for Saturday app orders, ensuring accurate promotion application.

## OD07-005

The revised skill determines the promotion based on the following conditions:\
**Target label**: "CNY 20 off"\
**Condition**: Apply "CNY 20 off" if **any of the following** are true:\
1. The customer is a first-time order (a) **or** is a member (b),\
2. The order was placed via the app (c) **or** the subtotal is at least CNY 200 (d),\
3. The order includes a store-brand item (e) **or** was placed on Saturday/Sunday (f).\

If none of these conditions are true, the default is "No promotion".\

**Predicted correctness**:\
- The rule aligns with the in_bucket records where "CNY 20 off" was applied when at least one condition was satisfied.\
- The fifth in_bucket record (where "CNY 20 off" was incorrectly predicted as false) highlights uncertainty: the original conditions (a AND b) were insufficient, but revising to (a OR b) resolves this.\
- Cross_feedback examples (e.g., "Double points" or "Free shipping") suggest other promotions exist, but the task focuses on the conditions for "CNY 20 off".\

**Uncertainty**:\
- The rule does not account for promotions like "Double points" or "Free shipping", which may depend on additional conditions not specified in the task.\
- The fifth in_bucket record's correct label ("CNY 20 off") implies the rule must prioritize (a OR b) over (a AND b), but this requires further validation.

## OD07-006

The revised skill determines the promotion based on the following conditions:\
**If a customer has no prior orders (a), is a member (b), and the merchandise subtotal is at least CNY 200 (d), then "Double points" is applied, regardless of other conditions.**\

This rule is supported by the two in_bucket records where all three conditions (a, b, d) are true and the promotion "Double points" is consistently applied. However, the cross_feedback reveals contradictions, such as cases where a=0, b=Member, d=218, but the correct label was "No promotion" or "CNY 20 off." These inconsistencies suggest that the original rule may not account for other factors like the order channel (c) or product brands (e).\

**Target Label:** "Double points"\
**Condition:** a (no prior orders), b (member), and d (subtotal ≥ CNY 200).\
**Predicted Correctness:** The rule is partially supported but contradicted by cross_feedback cases. The uncertainty arises from unobserved scenarios where other conditions (e.g., order channel, product brands) may override the stated conditions.\

**Key Uncertainty:** The presence of conflicting cases (e.g., a=0, b=Member, d=218 with "No promotion" or "CNY 20 off") indicates that additional factors (not explicitly included in the original rule) may influence the promotion. The revised skill prioritizes a, b, and d as critical conditions but cannot fully resolve contradictions without further data.

## OD07-007

The reusable skill is: "Free shipping" is applied if the customer is a member (b). This is supported by both observations, where the correct label "Free shipping" corresponds to the customer's membership status being "Member" (b is true in both cases). The conditions are ordered such that b is checked first, and if true, it directly triggers the promotion, overriding other potential conditions (d or e). This rule aligns with the observed outcomes, as both instances where b is true result in "Free shipping" being correctly applied.

## OD07-008

**Revised Skill:**\
The promotion is determined by the following conditions in order:\
1. If the order is placed via the app (c is true) **and** the subtotal is less than CNY 200 (d is false), then the promotion is **"CNY 20 off"**.\
2. If the order is placed via the website (c is false) **and** the subtotal is less than CNY 200 (d is false) **and** the order is on a weekday (f is false), then the promotion is **"Free shipping"**.\
3. If the order is placed via the website (c is false) **and** the subtotal is less than CNY 200 (d is false) **and** the order is on a weekend (f is true), then the promotion is **"CNY 20 off"**.\
Otherwise, the default promotion is **"No promotion"**.\

**Target Label:** "CNY 20 off"\
**Condition on Public Facts:** (c is true) AND (d is false)\
**Predicted Correctness:** True (based on cross_feedback examples where these conditions were met and the correct label was "CNY 20 off").\

**Uncertainty:**\
- The rule does not explicitly account for cases where the correct label is "Free shipping" or "Double points" when the subtotal is ≥ CNY 200 (d is true).\
- Membership status (b) and store-brand items (e) are not factors in the revised conditions, as the cross_feedback examples showed correct labels applied regardless of these factors.\
- Cases involving "Double points" (e.g., d is true) require further analysis, as the evidence does not conclusively determine their conditions.
