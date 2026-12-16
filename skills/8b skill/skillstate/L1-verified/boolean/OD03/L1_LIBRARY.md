# L1 Skill Library

## OD03-001

The revised skill determines the promotion based on the following conditions, prioritizing the first true condition:\
1. **If the customer has no prior orders (a) AND is a member (b)** → "Double points".\
2. **If the order is placed on a weekend (f) AND through the app (c)** → "Free shipping".\
3. **If the order includes a store-brand item (e) AND the subtotal is at least CNY 200 (d)** → "CNY 20 off".\
**Default**: "No promotion".\

**Target Label**: "Double points"\
**Condition**: The order meets the first condition (a AND b).\
**Predicted Correctness**: True (the correct label aligns with the first condition).\

**Uncertainty**: The default "No promotion" may still apply in cases where none of the three conditions are met. The exact logic for overlapping conditions (e.g., when multiple conditions are true) remains unclear.\

**Revised Logic**:\
The conditions are reordered to prioritize "Double points" (a AND b) first, followed by "Free shipping" (f AND c), and "CNY 20 off" (e AND d). This aligns with cross-feedback examples where "Double points" was the correct label despite other conditions being met. The default "No promotion" is used only when none of the three conditions are satisfied.

## OD03-002

**Revised Skill:**\
**Target Label:** "Free shipping"\
**Condition:** The order was placed on Saturday or Sunday.\
**Predicted Correctness:** True\

**Rationale:**\
- The cross_feedback and in_bucket records show that weekend orders (Saturday/Sunday) consistently apply "Free shipping" regardless of subtotal or store-brand status. For example, a Saturday order with a subtotal of 86 and store-brand item was correctly labeled "Free shipping" (verdict: counterexample).\
- The original rule incorrectly prioritized store-brand + subtotal ≥200 for "CNY 20 off," but weekend promotions (e.g., "Free shipping") override this.\
- The in_bucket record with a Saturday order (subtotal 218, store-brand) was mislabeled "Double points" (incorrect), confirming that weekend orders should trigger "Free shipping" first.\

**Uncertainty:**\
- Cases where weekend orders do not apply "Free shipping" (e.g., if other conditions override) remain unresolved.\
- The role of "Double points" (app usage) and "CNY 20 off" (store-brand + subtotal ≥200) in non-weekend scenarios is unclear due to limited data.\

**Key Takeaway:**\
Weekend orders (Saturday/Sunday) are the highest priority for "Free shipping," overriding other conditions. The original rule’s focus on store-brand + subtotal ≥200 is invalid in this context.

## OD03-003

The skill identifies that when the submitted label is "Free shipping" and the order meets **d (subtotal ≥200)** and **f (Saturday)**, but lacks **c (app placement)** and **b (membership)**, the correct label is not "Free shipping". This is derived from two cases where these conditions were true but the label was incorrect, indicating that "Free shipping" requires additional unmet criteria (like app placement or membership).

**Testable condition**: If the submitted label is "Free shipping" and the order satisfies **d AND f** but fails **c OR b**, then the correct label is not "Free shipping". This rule excludes "Free shipping" in scenarios where the promotion's prerequisites (app channel or membership) are unmet, even if subtotal and day are sufficient.

## OD03-004

The skill determines the promotion based on the following priority conditions:\
**If** the order includes a store-brand item (**e**) or is placed on a Saturday/Sunday (**f**), then apply **"Free shipping"**.\
**Else if** the subtotal is ≥200 (**d**) or ordered via the app (**c**), then apply **"CNY 20 off"**.\
**Else if** it is a first order (**a**) or the customer is a member (**b**), then apply **"Double points"**.\
**Otherwise**, apply **"No promotion"**.\

This rule aligns with the observations where all incorrect submissions of "No promotion" were overridden by the first condition (store-brand item or weekend order), which triggered "Free shipping" for all cases. The conditions use all six facts (a-f) exactly once across the three prioritized checks.

## OD03-005

The promotion "CNY 20 off" is applied when the customer is a member (b) and placed the order through the app (c). This condition overrides other potential promotions because it is evaluated first. The key is that membership and app usage together trigger this specific discount, even if other conditions like subtotal or day of week are not met.

**Skill:** If the customer is a member (b) and ordered via the app (c), apply "CNY 20 off". This rule prioritizes membership and app channel as the primary criteria for the promotion, regardless of subtotal or other factors.

## OD03-006

The skill is: If the customer is a member (b) and placed the order via the app (c), then "Double points" is applied. This rule is supported by the observation where these two facts were true, and the correct label was "Double points". The rule excludes other labels by prioritizing this condition first, ensuring it applies before checking other conditions.

## OD03-007

**Revised Skill:**\
The applicable promotion is determined by the following conditions, evaluated in order:\
**Target Label:** "Free shipping"\
**Conditions:**\
1. **The order was placed on Saturday/Sunday (f)** AND **the merchandise subtotal is less than CNY 200 (¬d)**.\
2. **The customer is a first-time order (a)** OR **is a member (b)**.\
3. **Placed through the app (c)** OR **subtotal ≥ CNY 200 (d)**.\

**Default:** "No promotion"\

**Predicted Correctness:**\
- The revised rule aligns with **in_bucket records** where "Free shipping" was correct (e.g., orders on weekends with subtotals < CNY 200).\
- **Uncertainty remains** in cases where multiple conditions overlap (e.g., a member with a store-brand item on a weekend), as the priority order may not resolve conflicts.\
- The original rule's conditions were misaligned with promotions, leading to contradictions in cross_feedback examples. The revised rule prioritizes conditions that better match observed outcomes (e.g., weekends with subtotals < CNY 200 for "Free shipping").\

**Key Revisions:**\
- Adjusted the target label to "Free shipping" based on in_bucket examples where this promotion was correct despite meeting conditions like store-brand items or weekend placements.\
- Reordered conditions to prioritize criteria that align with the correct promotions, such as weekend placements (f) and subtotals < CNY 200 (¬d) for "Free shipping."\
- Retained the default "No promotion" for cases where none of the conditions apply.\

**Unresolved Ambiguity:**\
- Overlapping conditions (e.g., a member with a store-brand item on a weekend) may still lead to ambiguity, as the priority order could influence which promotion is applied.\
- Further refinement is needed to clarify how overlapping conditions are resolved in such scenarios.\

**Note:** The cross_feedback examples highlight contradictions in the original rule, but the revised skill focuses on aligning conditions with observed outcomes in the in_bucket data. The target label and conditions are adjusted to better reflect the promotions applied in the provided examples.

## OD03-008

The skill is: **If the order includes a store-brand item (e) and the subtotal is at least CNY 200 (d), then the promotion is "No promotion"**. This is supported by the two observations where both conditions (e and d) are true, and the correct label is "No promotion". The presence of e and d in both cases, despite other varying facts (like membership status or order channel), consistently leads to the default promotion. This suggests that when e and d are met, the system defaults to "No promotion", possibly because these conditions do not align with any of the prioritized promotion rules.
