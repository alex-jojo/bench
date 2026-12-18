# L1 Skill Library

## OD09-001

**Revised Skill:**\
The promotion is determined by the following prioritized conditions:\
1. **If the order is placed on a weekend (f) and the subtotal is ≥ CNY 200 (d), and does not include a store-brand item (e)**, apply **"CNY 20 off"**.\
2. **Else if the customer is a member (b) or placed via app (c)**, apply **"Double points"**.\
3. **Else if the order includes a store-brand item (e)**, apply **"No promotion"**.\
**Default**: **"No promotion"**.\

**Target Label**: "CNY 20 off"\
**Condition**: If (f AND d AND NOT e) → "CNY 20 off"\
**Predicted Correctness**: True for weekend/subtotal cases without store-brand items, False otherwise.\

**Uncertainty**:\
- The interaction between "member" and "app" conditions remains unobserved in edge cases (e.g., when both are true).\
- The prioritization of store-brand items (e) over weekend/subtotal (f AND d) is now explicit, but further validation is needed for overlapping scenarios.\

**Key Adjustments**:\
- The original rule's first condition (f AND d) was incorrect because store-brand items (e) could override it. The revised condition adds "NOT e" to ensure "CNY 20 off" only applies when no store-brand items are present.\
- The second condition (b OR c) now applies only after excluding store-brand items and weekend/subtotal cases.\
- The third condition (e) explicitly prioritizes store-brand items, resolving conflicts with the default.\

**Validation**:\
- The in_bucket records and cross_feedback align with the revised rule, as "CNY 20 off" is only applied when (f AND d AND NOT e), and "No promotion" is applied when e is true or conditions fail.\
- The cross_feedback examples where the model predicted "Double points" but the correct label was false are resolved by the revised prioritization of e and the exclusion of e in the first condition.

## OD09-002

The skill is: If the merchandise subtotal is at least CNY 200 (d), then the promotion is "CNY 20 off". This rule is testable by checking whether the subtotal meets the threshold (d) and whether the promotion label aligns with "CNY 20 off" when the condition is true. The example's incorrect submission of "Double points" suggests that the correct promotion for d being true is "CNY 20 off". Rejection of "Double points" excludes that label, confirming the rule.

## OD09-003

The promotion applied is determined by the following priority rules:\
- If the merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**.\
- If the order includes a store-brand item (e) and the subtotal is less than CNY 200, apply **"Double points"**.\
- Otherwise, default to **"No promotion"**.\

This rule excludes "Free shipping" in all observed cases, as the conditions for that promotion (e.g., weekend orders or specific channel requirements) are not met. The testable condition is: **If d is true, apply "CNY 20 off"; else, if e is true, apply "Double points"; else, default to "No promotion."**

## OD09-004

A reusable skill that determines the correct promotion based on the conditions is:\
If the customer is a member (b) and ordered via the app (c), apply "Double points". Otherwise, if the order includes a store-brand item (e) or the subtotal is ≥200 (d), apply "CNY 20 off". If the order was placed on Saturday (f), apply "Free shipping". Otherwise, default to "No promotion".\

This rule aligns with the observed cases where "No promotion" was incorrect, as the correct promotions for the instances would be "Double points" (for app members), "CNY 20 off" (for store-brand or subtotal ≥200), or "Free shipping" (for Saturday orders). The skill prioritizes app membership first, then store-brand/subtotal thresholds, and finally Saturday placement.

## OD09-005

The revised skill prioritizes promotions based on the following conditions, ensuring that "Double points" is applied when the customer is a regular customer and the order is not on a Saturday, while maintaining the original conditions for "CNY 20 off" and "No promotion".

**Target Label:** "Double points"\
**Condition:** If the customer is a regular customer (NOT b) AND the order is not on Saturday (NOT f), apply "Double points".\
**Predicted Correctness:** True\

This adjustment accounts for cross-feedback cases where "Double points" was the correct label for orders placed by regular customers on non-Saturday days, while preserving the original conditions for "CNY 20 off" and "No promotion". The revised rule ensures that the six facts (a, b, c, d, e, f) are used exactly once across the three conditions, with the third condition explicitly addressing the new promotion criteria.

## OD09-006

The reusable skill is to apply **"Double points"** when either the order was placed through the app **and** includes a store-brand item, or the merchandise subtotal is at least CNY 200. This is derived from observing that in all correct cases, the promotion was triggered by these conditions, while the default ("No promotion") applies only when none of these conditions are met. The skill prioritizes these conditions in order, ensuring the first true condition determines the promotion.

**Testable condition:**\
If the order was placed through the app (`c`) **and** includes a store-brand item (`e`), or the merchandise subtotal is at least CNY 200 (`d`), then the promotion is **"Double points"**. Otherwise, check other conditions or default to "No promotion."\

This rule aligns with the observed patterns where the correct label was consistently "Double points" when either `c` and `e` were true or `d` was true, and excludes other promotions like "CNY 20 off" or "Free shipping" in these cases.
