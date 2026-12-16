# L1 Skill Library

## OD02-001

The target label is **"CNY 20 off"**, applied when **the order includes a store-brand item (e)** and **the order was placed on Saturday (f)**, **and the merchandise subtotal is at least CNY 200 (d)**. This rule is supported by in_bucket records where e and f are true with d true (e.g., store-brand item, Saturday order, subtotal ≥200), but contradicted by cross_feedback cases where e, f, and d are true but the correct label differs (e.g., "Double points" or "No promotion"). The uncertainty lies in whether additional conditions (e.g., membership status b, order channel c) or exceptions exist. The revised skill remains: **If e and f are true, and d is true, then "CNY 20 off" is applied.** Predicted correctness aligns with in_bucket data but is contradicted by cross_feedback cases where e, f, and d are true but the correct label differs.

## OD02-002

The reusable skill is: If the order does not meet any of the conditions (a AND b, c OR d, e AND f), then the promotion is "No promotion". This rule aligns with the observation where the submitted label "Double points" was incorrect, and the correct outcome would be "No promotion" since none of the three conditions (first order and membership, app or subtotal ≥200, store-brand item on weekend) were satisfied. The testable condition is that the absence of any of these three conditions triggers the default promotion.

## OD02-003

The skill is: "Free shipping" is only applicable when the order is placed on a Saturday or Sunday (fact f). If the order day is not a weekend, "Free shipping" is not the correct promotion. This explains why both observations, where the order was placed on Wednesday (f is false), resulted in "Free shipping" being incorrect. The rule excludes "Free shipping" unless the order occurs on a weekend.

## OD02-004

The promotion applied is determined by evaluating the following ordered conditions:\
1. **If the customer is a first-time order (a) or a member (b)**, apply **Double points**.\
2. **If the order was placed via app (c) or the subtotal is at least CNY 200 (d)**, apply **CNY 20 off**.\
3. **If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)**, apply **Free shipping**.\
**Default**: If none of the above conditions are met, apply **No promotion**.\

This rule prioritizes the first true condition in the sequence, ensuring promotions are applied based on the most specific or earliest-occurring criteria. The submitted label "No promotion" is incorrect in all cases because the correct promotion is triggered by one of the three conditions (a, d, or e).

## OD02-005

**Revised Skill:**\
**Target label:** "CNY 20 off"\
**Condition:** The customer has no prior completed orders (a), is a member (b), the merchandise subtotal is at least CNY 200 (d), and the order was placed via the website (c = Website).\

**Predicted correctness:**\
- **True** if all four conditions (a, b, d, c = Website) are met.\
- **False** if any condition is unmet, or if the order was placed via the app (c = App).\

**Uncertainty:**\
- Cases where the order includes store-brand items (e) or occurs on weekends (f) are not explicitly addressed. These factors may influence other promotions but are excluded from the current conditions.\

**Rationale:**\
The in-bucket examples confirm that "CNY 20 off" is applied when a, b, d, and c = Website are satisfied. Cross-feedback records show that deviations from these conditions (e.g., c = App, d < 200) result in different promotions or "No promotion." The revised rule explicitly includes the order channel (c = Website) to align with observed cases, while excluding app-based orders and subtotals below 200. Store-brand items (e) and weekends (f) are not part of the current condition, leaving their impact unresolved.

## OD02-006

The reusable skill is to apply "Double points" when any of the following conditions are met in order: (a) the customer has no prior orders **or** is a member, (b) the order was placed through the app **or** the subtotal is at least CNY 200, or (c) the order includes a store-brand item **or** was placed on a Saturday. If none of these conditions are satisfied, the default is "No promotion". This rule aligns with all correct observations where "Double points" was applied, prioritizing earlier conditions to ensure consistency.

## OD02-007

The revised skill prioritizes the merchandise subtotal (d) as the primary condition for promotions. If the subtotal is at least CNY 200 (d), the promotion is "CNY 20 off". If d is false but the order was placed through the app (c) and on a weekend (f), the promotion is "Free shipping". Otherwise, the default is "No promotion". The original rule was too narrow, as cross-feedback examples showed that "CNY 20 off" applies when d is true, overriding app/weekend conditions. However, some cases with d true and "Double points" as the correct promotion remain unexplained, leaving uncertainty about other factors.

**Target label**: "CNY 20 off"\
**Condition**: If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (d), then apply "CNY 20 off".\
**Predicted correctness**: True for cases with d true, false for cases where d is false but c and f are true (e.g., cross-feedback examples). Remaining uncertainty exists for cases where d is true but "Double points" is correct.

## OD02-008

The revised skill determines the promotion based on the following prioritized conditions:\
- **"Double points"** applies if the customer is a member (**b true**) and ordered through the app (**c true**).\
- **"Free shipping"** applies if the order is through the app (**c true**) and the subtotal is ≥ CNY 200 (**d true**).\
- **"CNY 20 off"** applies if the subtotal is ≥ CNY 200 (**d true**).\
- **"No promotion"** is the default if none of the above conditions are met.\

**Target label**: "No promotion"\
**Condition**: The promotion is determined by checking the three prioritized conditions in order. If none are met, default to "No promotion".\
**Predicted correctness**: The rule aligns with the in_bucket example (correctly identifies "No promotion") and accounts for cross_feedback contradictions by prioritizing promotions based on explicit conditions.\

**Explanation**:\
- The original rule incorrectly assumed "No promotion" applied when the app was not used (**c false**) and the subtotal was below 200 (**d false**), but cross_feedback revealed that promotions like "Double points" and "Free shipping" depend on membership status and app usage.\
- The revised conditions prioritize promotions that explicitly require app usage and membership, ensuring consistency with observed examples.\
- The default "No promotion" is only triggered when none of the other conditions are satisfied.
