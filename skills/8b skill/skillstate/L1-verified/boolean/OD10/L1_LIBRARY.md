# L1 Skill Library

## OD10-001

**Revised Skill:**\
The target label is **"No promotion"**. The conditions prioritize promotions based on the order day (f) and other factors. If the order is placed on a Saturday or Sunday (f), the promotion defaults to **"No promotion"**. If not, check for a first-time order (a) and app placement (c) for **"Double points"**. If neither applies, check if the merchandise subtotal (d) is ≥200 for **"CNY 20 off"**. If none of these conditions are met, default to **"No promotion"**.\

**Condition:**\
- If `f` (Saturday/Sunday) is true → **"No promotion"**.\
- Else, if `a` (first-time) and `c` (app) are true → **"Double points"**.\
- Else, if `d` (subtotal ≥200) is true → **"CNY 20 off"**.\
- Else → **"No promotion"**.\

**Predicted Correctness:**\
True (the rule aligns with cross-feedback examples where "No promotion" is correct when f is true, and "Double points" only when a/c are true without f. It avoids contradictions where d/e were previously misapplied).\

**Key Adjustments:**\
- Prioritized `f` (weekend) as the primary override for "No promotion", resolving contradictions in cross-feedback examples.\
- Removed reliance on `e` (store-brand) as a standalone condition for "CNY 20 off", as it often failed in test cases.\
- Retained "No promotion" as the default for unmet conditions, ensuring consistency with observed data.\

This rule reconciles the observed data by prioritizing weekend orders and first-time app users, while eliminating unreliable conditions like `e` or `d` alone.

## OD10-002

**Revised Skill:**\
The promotion is determined by the following conditions:\
**Target Label:**\
- **"CNY 20 off"** applies **only if** the merchandise subtotal is at least CNY 200 (**d**) **and** the order includes a store-brand item (**e**).\
- **"Free shipping"** applies **if** the order was placed on a weekend (**f**) **and** through the app (**c**).\
- **"Double points"** applies **if** the customer is a member (**b**) **and** the order is their first (**a**).\
- **"No promotion"** is the default otherwise.\

**Condition Order:**\
1. Check if **d** and **e** are true → apply **"CNY 20 off"**.\
2. Else, check if **f** and **c** are true → apply **"Free shipping"**.\
3. Else, check if **a** and **b** are true → apply **"Double points"**.\
4. Else, default to **"No promotion"**.\

**Predicted Correctness:**\
- The rule aligns with cross-feedback examples where **"CNY 20 off"** applies when **d** and **e** are true, **"Free shipping"** applies when **f** and **c** are true, and **"Double points"** applies when **a** and **b** are true.\
- **Uncertainty remains** for cases where **d** is true but **e** is false, or **f** is true but **c** is false, as the correct label for such scenarios is not fully determined by the evidence.\

**Key Adjustments:**\
- Prioritizes **"Free shipping"** over **"CNY 20 off"** when both **f** and **c** are true (as seen in cross-feedback examples).\
- Explicitly includes **a** (first order) and **b** (membership status) as conditions for **"Double points"**, which were previously unaccounted for.\
- Retains the original logic for **"CNY 20 off"** and **"No promotion"** but refines the condition order to resolve contradictions in cross-feedback data.

## OD10-003

The revised skill determines the promotion based on three conditions and a default, using each of the six facts exactly once. The conditions are evaluated in order, and the first true condition is applied. The target label is "CNY 20 off" when the order includes a store-brand item (e) and the subtotal meets the threshold (d). If these conditions are not met, the next condition checks for a weekend order (f) and subtotal threshold (d) for "Free shipping". If neither applies, the third condition checks for a first-time member (a) and membership status (b) for "Double points". If all conditions fail, the default "No promotion" is used.

**Target Label:** "CNY 20 off"\
**Condition:** (e and d)\
**Predicted Correctness:** True (when e and d are true)\
**Notes:** The conditions for "CNY 20 off" (e and d) and "Free shipping" (f and d) are prioritized over other promotions. The default "No promotion" applies if none of the conditions are met. The presence of store-brand items (e) and subtotal (d) are critical for triggering specific promotions, while membership (b) and order channel (c) influence other conditions. Uncertainty remains for cases where multiple conditions overlap.

## OD10-004

The correct promotion is determined by the first true condition in the ordered list of three conditions. The three conditions are evaluated in sequence:\
1. **(a AND b)**: If the customer has no prior orders and is a member, apply **Double points**.\
2. **(d OR f)**: If the subtotal is ≥CNY 200 or the order was placed on Saturday/Sunday, apply **Free shipping**.\
3. **(e)**: If the order includes a store-brand item, apply **CNY 20 off**.\
If none of the three conditions are met, the default is **No promotion**.\

In the provided examples, the submitted label "No promotion" was incorrect because the first condition (a AND b) or the second condition (d OR f) was met, triggering a valid promotion. This skill explains why the correct label differs from the submitted one.

## OD10-005

**Revised Skill:**\
The "CNY 20 off" promotion applies when the order includes a store-brand item (e), the merchandise subtotal is at least CNY 200 (d), and the customer is a member (b). Weekend placement (f) does not override this condition. This rule prioritizes e, d, and b as the primary factors, with no dependency on f.\

**Target Label:** "CNY 20 off"\
**Condition:** If the order includes a store-brand item (e), the merchandise subtotal is ≥ CNY 200 (d), and the customer is a member (b), apply "CNY 20 off".\

**Predicted Correctness:** True (consistent with in_bucket examples where e, d, and b are true, and the promotion is applied, regardless of f).\

**Uncertainty:** The cross_feedback examples highlight contradictions when e is false (e.g., third-party brands), which correctly block the promotion. However, the original rule incorrectly included f as a blocking condition, which is not supported by evidence. The in_bucket examples with f true (Saturday) still apply the promotion, confirming f is irrelevant. Remaining uncertainty lies in cases where e or d are false, but the rule correctly excludes such scenarios.

## OD10-006

**Revised Skill:**\
The correct promotion is determined by evaluating three conditions involving **d (subtotal ≥ 200)**, **e (store-brand item)**, and **f (weekend)**. However, the original rule is invalid because cases where **d, e, or f** are true still result in **"No promotion"** (contradicting the rule). The role of **a (first order)**, **b (membership)**, and **c (order channel)** remains unexplored, as they were not used in the revised rule.\

**Target Label:** "No promotion"\
**Condition:** If **d, e, or f** are true, the promotion is **"No promotion"** (contradicting the original rule). If all three are false, the default is **"No promotion"**.\

**Predicted Correctness:**\
- For in_bucket records, the model's predictions align with correct labels when **d, e, or f** are true (e.g., "No promotion").\
- For cross_feedback cases, the original rule's assumption that **d, e, or f** trigger **"CNY 20 off"** is invalid, as correct labels contradict this.\

**Uncertainty:**\
The rule assumes **d, e, or f** directly trigger **"CNY 20 off"**, but conflicting examples (e.g., d, e, f true but label "No promotion") suggest ambiguity. The role of **a, b, c** remains unexplored, as they were not used in the revised rule.
