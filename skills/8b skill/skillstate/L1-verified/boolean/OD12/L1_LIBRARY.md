# L1 Skill Library

## OD12-001

The correct promotion is "Free shipping" when the merchandise subtotal is at least CNY 200 (d) and the order is not on a weekend (f is false), and "Double points" when the order includes a store-brand item (e) and is placed on Saturday (f). The submitted label "CNY 20 off" is incorrect in both cases, indicating the promotion depends on these conditions rather than the customer's membership or order channel.

## OD12-002

**Revised Skill:**\
**Target label:** "CNY 20 off"\
**Condition:** The order includes a store-brand item (e) **OR** the merchandise subtotal is at least CNY 200 (d) **AND** the order was placed on Saturday or Sunday (f).\
**Predicted correctness:** True for cases where the condition is met; false otherwise.\

**Rationale:**\
- The cross_feedback reveals that "CNY 20 off" occurs even when e is false (e.g., 12 counterexamples), suggesting additional conditions (d and f) are critical.\
- The original rule (e alone) fails to account for these cases, so combining e with d and f aligns with observed patterns.\
- The default ("No promotion") applies when none of the conditions are met, consistent with in_bucket records.\
- Other promotions ("Free shipping," "Double points") lack consistent triggers, reinforcing the focus on "CNY 20 off."\

**Uncertainty:**\
- The interaction between d, f, and e remains ambiguous (e.g., does d override e? Does f apply independently?).\
- Unobserved cases (e.g., e false, d true, f false) may yield conflicting outcomes.\
- The role of a (first order), b (membership), and c (app channel) is unverified.\

**Key Observations:**\
- The cross_feedback includes 12 instances where "CNY 20 off" was correct despite e being false, implying d and f are also valid triggers.\
- In_bucket records confirm "No promotion" when e is false, supporting the default.\
- The rule assumes d and f are additive to e, but their exact combination (e.g., d **AND** f, or d **OR** f) requires further validation.\

**Conclusion:**\
The revised rule incorporates e, d, and f to address cross_feedback inconsistencies, but uncertainty persists due to unobserved interactions between facts. Further analysis of edge cases (e.g., d true, f false) is needed to refine the rule.

## OD12-003

The revised skill evaluates conditions in this priority order to determine the promotion:

1. **If the order was placed through the app (c) or the subtotal is ≥ CNY 200 (d)** → "CNY 20 off".\
2. **Else if the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)** → "Free shipping".\
3. **Else if the customer is a member (b) or it's their first order (a)** → "Double points".\
4. **Default**: "No promotion" if none apply.\

**Target Label**: "CNY 20 off"\
**Condition**: The promotion is "CNY 20 off" when the order was placed through the app (c) **or** the subtotal is ≥ CNY 200 (d), **regardless of membership status**.\
**Predicted Correctness**: True (based on cross-feedback examples where "CNY 20 off" was correct for app/subtotal conditions, overriding membership status).\

**Uncertainty**: The rule assumes that "CNY 20 off" takes precedence over membership status, but cases where membership (b) or first order (a) might still apply without conflicting with app/subtotal conditions remain unobserved.

## OD12-004

The promotion "CNY 20 off" is applied when the customer is a member and placed through the app (membership status is "Member" and order channel is "App") **or** the order is placed on Saturday. This rule captures all instances where the correct label was "CNY 20 off," as it satisfies either condition (c AND b) or f. The promotion does not depend on the subtotal, product brands, or prior orders.\

**Skill:**\
If (membership is "Member" AND order is placed through the app) OR the order is placed on Saturday, then apply "CNY 20 off."\
This rule is testable and aligns with all observed cases where the correct label was "CNY 20 off."

## OD12-005

**Revised Skill:**\
**Target Label:** "Double points"\
**Condition:** If the customer is a member (b) **AND** placed the order via the app (c), apply "Double points". If not, check if the merchandise subtotal is at least CNY 200 (d) **OR** the order includes a store-brand item (e) **OR** the order was placed on Saturday/Sunday (f) to apply "CNY 20 off". If none of these are true, default to "No promotion".\

**Predicted Correctness:**\
- **In_bucket:** True (the correct label "Double points" aligns with the revised rule, as b and c are true).\
- **Cross_feedback:** False for cases where "CNY 20 off" or other promotions were incorrectly applied (e.g., b and c true but "CNY 20 off" was labeled). The revised rule resolves contradictions by prioritizing b and c over d/e/f.\

**Uncertainty:**\
The conditions for "Free shipping" remain unobserved, and some cross_feedback entries may involve promotions not covered by the revised rule. The priority order (b/c > d/e/f) is inferred from the in_bucket example and cross_feedback contradictions but may not fully resolve all edge cases.\

**Key Adjustments:**\
1. The revised rule maintains the original priority of (b and c) over (d/e/f), as supported by the in_bucket example.\
2. Cross_feedback contradictions (e.g., b and c true but "CNY 20 off" applied) suggest potential exceptions or unobserved factors (e.g., subtotal thresholds or additional conditions).\
3. "Free shipping" is not explicitly addressed in the rule, leaving its applicability unresolved.\

**Conclusion:**\
The revised rule prioritizes "Double points" for members placing orders via the app. Other promotions are applied based on d/e/f, with "No promotion" as the default. However, the rule cannot fully account for all edge cases, particularly involving "Free shipping" or unobserved exceptions in cross_feedback.

## OD12-006

**Revised Skill:**\
The promotion is determined by the following priority order:\
1. **Weekend orders (f)** → Apply "Double points" if true.\
2. **Store-brand item (e)** → Apply "CNY 20 off" if true.\
3. **Subtotal threshold (d)** → Apply "Free shipping" if true.\
4. **Default** → "No promotion" if none of the above apply.\

**Target Label:** "Double points"\
**Condition:** If the order was placed on a weekend (f), apply "Double points." If not, check if the order includes a store-brand item (e) for "CNY 20 off." If neither, check if the subtotal is at least CNY 200 (d) for "Free shipping." Otherwise, apply "No promotion."\

**Predicted Correctness:**\
- **In_bucket:** Correct (f is false, e is false, d is true → "Free shipping" matches the submitted label).\
- **Cross_feedback:** Contradictions arise when conditions overlap (e.g., e and f both true, but "Double points" overrides "CNY 20 off"). Uncertainty remains in cases where multiple conditions are true, as the priority order may not fully resolve conflicts.\

**Uncertainty:**\
The interaction between weekend orders (f) and store-brand items (e) is unresolved. For example, when both e and f are true, the correct label may depend on whether f (weekend) or e (store-brand) takes precedence, which is not fully clarified by the data.

## OD12-007

The revised skill determines the promotion based on the following conditions:\
- **Double points** if the order includes a store-brand item (e is true).\
- **CNY 20 off** if the order's subtotal is at least CNY 200 (d is true) **or** was placed on a weekend (f is true).\
- **No promotion** if none of the above conditions apply.\

### Target Label:\
**CNY 20 off** (if d or f is true), **Double points** (if e is true), or **No promotion** (otherwise).\

### Predicted Correctness:\
- For the in_bucket example, the correct label is **Double points** (e is true), but the submitted label was **No promotion** (incorrect).\
- Cross_feedback confirms that promotions apply when e, d, or f are true, and "No promotion" is only valid when all conditions are false.\

This rule prioritizes store-brand items first, then subtotal/weekend, ensuring consistency with observed promotions. Remaining uncertainty exists for cases where multiple conditions overlap (e.g., e and d/f true).
