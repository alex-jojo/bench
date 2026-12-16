# L1 Skill Library

## OD03-001

The skill is to determine the applicable promotion based on specific conditions. If the order includes a store-brand item (e) and the subtotal is at least CNY 200 (d), apply "CNY 20 off". If the order is placed on a weekend (f) and through the app (c), apply "Free shipping". If the customer has no prior orders (a) and is a member (b), apply "Double points". Otherwise, default to "No promotion". The submitted label "CNY 20 off" was incorrect because the subtotal (86 CNY) did not meet the CNY 200 threshold, and no other conditions were satisfied.

## OD03-002

The skill is determined by checking if the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item. If both are true, the promotion is **CNY 20 off**. If not, check if the order was placed on a weekend. If so, the promotion is **Free shipping**. If none of these conditions are met, the default is **No promotion**. This rule aligns with the observed cases where "Double points" was incorrect, as the correct labels would be "CNY 20 off" (for the first order) and "No promotion" (for the second order).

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

The promotion "Free shipping" is applied if the order meets **any** of the following conditions, evaluated in this priority order:\
1. **The customer is a first-time order (a)** or **is a member (b)**.\
2. **Placed through the app (c)** or **subtotal ≥ CNY 200 (d)**.\
3. **Includes a store-brand item (e)** or **placed on Saturday/Sunday (f)**.\

If none of these conditions are met, the default promotion is **"No promotion"**.\

This rule aligns with all observations where "Free shipping" was correct, as each instance satisfied at least one condition. The priority ensures that earlier conditions (e.g., membership status) override later ones (e.g., weekend orders) if both apply.

## OD03-008

The skill is: **If the order includes a store-brand item (e) and the subtotal is at least CNY 200 (d), then the promotion is "No promotion"**. This is supported by the two observations where both conditions (e and d) are true, and the correct label is "No promotion". The presence of e and d in both cases, despite other varying facts (like membership status or order channel), consistently leads to the default promotion. This suggests that when e and d are met, the system defaults to "No promotion", possibly because these conditions do not align with any of the prioritized promotion rules.
