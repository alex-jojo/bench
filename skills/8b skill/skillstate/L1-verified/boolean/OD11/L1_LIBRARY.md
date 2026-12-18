# L1 Skill Library

## OD11-001

**Revised Skill:**\
The promotion applied depends on the following conditions, evaluated in order:\
1. **"Free shipping"** if the order includes a store-brand item (e) **and** was placed on a weekend (f).\
2. **"CNY 20 off"** if the order was placed through the app (c) **and** the subtotal is at least CNY 200 (d).\
3. **"Double points"** if the customer is a first-time order (a) **and** a member (b).\
Default: **"No promotion"** if none of the above conditions apply.\

**Target Label:** "Free shipping"\
**Condition:** The order includes a store-brand item (e) **and** was placed on a weekend (f).\
**Predicted Correctness:** True (if conditions e and f are met).\

**Uncertainty:**\
- The original rule's priority for "Double points" (a and b) may conflict with cases where other conditions (e.g., e and f) are also true. However, the evidence suggests that "Free shipping" (e and f) is prioritized over "Double points" in cases where both conditions are met, as seen in cross_feedback examples.\
- The cross_feedback examples indicate that "Free shipping" is the correct label for cases where e and f are true, even if a and b are also true. This implies that the original condition order (prioritizing "Double points" over "Free shipping") may be incorrect.\
- The in_bucket records and cross_feedback examples highlight inconsistencies in the original skill's logic, particularly when multiple conditions overlap. The revised rule addresses these conflicts by prioritizing "Free shipping" (e and f) over "Double points" (a and b) to align with observed outcomes.\
- Remaining uncertainties include cases where conditions e and f are not met, but other conditions (e.g., a and b) apply, or when no conditions are met. These scenarios are left unobserved due to insufficient data.

## OD11-002

The correct promotion for the given observations is determined by evaluating conditions in a specific order. The reusable skill is:\
**If the merchandise subtotal is at least CNY 200 and includes a store-brand item (d AND e), apply "CNY 20 off". If the order was placed on Saturday/Sunday and through the app (f AND c), apply "Free shipping". If the customer has no prior orders and is a member (a AND b), apply "Double points". Otherwise, apply "No promotion".**\

This rule aligns with the observations where "Double points" was submitted but incorrect. The conditions (d AND e) and (f AND c) are prioritized over (a AND b), ensuring promotions like "CNY 20 off" or "Free shipping" are applied when applicable. The default "No promotion" covers cases where none of the conditions are met.

## OD11-003

The skill is: **"Free shipping" is applied if the order was placed through the app (c) and the merchandise subtotal is at least CNY 200 (d). If neither condition is met, the promotion defaults to "No promotion."**\

This rule aligns with the observed cases where "Free shipping" was incorrectly submitted. Both instances lacked either the app channel (c) or the subtotal threshold (d), so the default "No promotion" would apply. The skill explicitly rejects "Free shipping" when these conditions are unmet, ensuring the correct label is determined by the first applicable condition.

## OD11-004

**Revised Skill:**\
The promotion "CNY 20 off" is applied when the order includes a store-brand item (e) and was placed on Saturday (f), **but only if** the order was placed through the app (c) **and** the subtotal is at least CNY 200 (d). If these conditions are met, the promotion is "CNY 20 off"; otherwise, the default is "No promotion."\

**Target Label:** "CNY 20 off"\
**Condition:** (e AND f AND c AND d)\
**Predicted Correctness:**\
- **In-bucket records** (e, f, c, d all true) show the correct label as "No promotion," contradicting the revised rule. This indicates uncertainty about the role of c and d.\
- **Cross-feedback** reveals inconsistencies: some cases with e, f, and c/d true result in "CNY 20 off" (counterexamples), while others with e, f, and c/d true result in "No promotion" (also counterexamples).\

**Uncertainty:**\
The revised rule (e, f, c, d → "CNY 20 off") is inconsistent with both in-bucket and cross-feedback data. The true condition remains unresolved due to conflicting examples. The role of c (app) and d (subtotal) is unclear, and the original reliance on e and f alone is insufficient.\

**Conclusion:**\
The promotion depends on e and f, but additional factors (c, d, or membership status) may override it. However, the exact combination of conditions that reliably trigger "CNY 20 off" cannot be determined from the provided data.

## OD11-005

The promotion "CNY 20 off" is applied when the merchandise subtotal before discounts and excluding shipping is at least CNY 200. This condition (fact d) is the first true condition in both observations, triggering the promotion regardless of other factors like store-brand items or order days. The skill is validated by the consistent application of "CNY 20 off" in scenarios where the subtotal meets the threshold, even when other conditions (e.g., store-brand items) are absent. The rule is testable and aligns with the observed outcomes.

**Skill:** If the merchandise subtotal before discounts and excluding shipping is at least CNY 200, apply "CNY 20 off".

## OD11-006

The revised skill determines the promotion based on the following conditions, evaluated in order. If any condition is true, the corresponding promotion is applied. If all conditions are false, the default is **"No promotion"**.

**Target Label**: "No promotion"\
**Condition**:\
1. **CNY 20 off**: Order placed via the app (**c**) and subtotal ≥ CNY 200 (**d**).\
2. **Free shipping**: Order includes a store-brand item (**e**) and placed on Saturday/Sunday (**f**).\
3. **Double points**: First order (**a**) and customer is a member (**b**).\

**Predicted Correctness**:\
- If any of the three conditions are true, the corresponding promotion is applied.\
- If all three are false, the default **"No promotion"** is used.\

This structure aligns with the observed outcomes, prioritizing **CNY 20 off** over **Double points** and **Free shipping** to resolve conflicts in the cross-feedback examples. The revised logic ensures consistency with the data, where the original conditions' order caused discrepancies.
