# L1 Skill Library

## OD05-001

**Revised Skill:**\
The promotion is determined by the following priority rules:\
1. **"CNY 20 off"** applies if the order includes a store-brand item (e).\
2. **"Free shipping"** applies if the order is placed on a weekend (f) and does not include a store-brand item (e).\
3. **"Double points"** applies if the customer is a member (b) and the subtotal is at least CNY 200 (d), **or** if the customer is a first-time order (a).\
4. **"No promotion"** is the default otherwise.\

**Target Label:** "Double points"\
**Condition:**\
- If **e** is true → "CNY 20 off".\
- Else if **f** is true → "Free shipping".\
- Else if **b** and **d** are true **or** **a** is true → "Double points".\
- Else → "No promotion".\

**Predicted Correctness:**\
- "CNY 20 off" is valid when **e** is true.\
- "Free shipping" is valid when **f** is true and **e** is false.\
- "Double points" is valid when **b** and **d** are true or **a** is true, and **e** and **f** are false.\
- "No promotion" is valid otherwise.\

**Uncertainty:**\
- The role of **c** (order channel) and **a** (first order) remains unobserved, as they were not explicitly tied to promotions in the data.\
- The condition for "Double points" now includes **a** (first order) to resolve contradictions in cross_feedback, though this introduces ambiguity about whether **a** overrides **b** and **d**.\

**Alignment with Feedback:**\
- The revised rule resolves contradictions by prioritizing **e** for "CNY 20 off" and explicitly including **a** for "Double points" in cases where **b** and **d** are false.\
- Remaining uncertainty exists for scenarios involving **c** (app channel) or **a** (first order) due to insufficient data.

## OD05-002

**Revised Skill:**\
The correct promotion is determined by the following priority-based conditions:\
1. **If the order was placed through the app (c)** → "CNY 20 off".\
2. **If the order was placed on Saturday or Sunday (f)** → "Free shipping".\
3. **If the order includes a store-brand item (e) and the subtotal is at least CNY 200 (d)** → "Double points".\
**Default:** "No promotion".\

**Target Label:** "Double points"\
**Condition:** The promotion is "Double points" **only if** the order includes a store-brand item (e) **and** the subtotal meets the CNY 200 threshold (d), **and** none of the higher-priority conditions (c or f) are met.\

**Predicted Correctness:**\
- **Consistent:** 1 (cases where e and d are true, and c/f are false).\
- **Contradicted:** 4 (cases where e and d are true but c or f override, or other unobserved factors apply).\
- **Unknown:** 3 (cases where conditions overlap or additional factors are unobserved).\

**Uncertainty:** The rule now prioritizes app placement (c) and weekend orders (f) over store-brand/subtotal (e/d), aligning with cross-feedback. However, the exact priority of conditions (e.g., whether c/f override e/d) remains unclear in some cases. The original target label ("Double points") is only valid when e/d are true and higher-priority conditions are absent.

## OD05-003

**Revised Skill**\
**Target Label**: "Double points"\
**Condition**: **b (membership status is "Member") AND c (order placed through the app)**\

**Predicted Correctness**: True\
**Reasoning**:\
The original rule incorrectly prioritized **f (weekend) AND b (membership)** for "Double points," but cross-feedback examples show this is inconsistent. The revised condition **b AND c** aligns with observed cases where "Double points" applied even when **f** was false (e.g., orders on non-weekends). For instance, in cross-feedback entries where the customer was a **member (b)** and ordered via the **app (c)**, the correct label was "Double points" despite the order day (Wednesday). This suggests the promotion depends on **membership and app usage**, not the day of the week.\

**Key Adjustments**:\
1. **Eliminated reliance on f (weekend)** for "Double points."\
2. **Added c (app channel)** as a critical factor, as "Double points" applies when the customer is a member and uses the app.\
3. **Revised "CNY 20 off"** to depend on **d (subtotal ≥ CNY 200)** alone, as cross-feedback shows it can occur without **e (store-brand item)**.\
4. **"Free shipping"** remains unobserved in this rule, as its conditions are not explicitly tested in the data.\

**Uncertainties**:\
- Cases where **b AND c** are false (e.g., non-members or website orders) remain unobserved.\
- Conflicts arise when **d** is true but **e** is false, requiring further data to validate "CNY 20 off" conditions.

## OD05-004

**Revised Skill:**\
The correct promotion is determined by evaluating three conditions in order:\
1. **If the order includes a store-brand item (e) AND the subtotal is ≥ CNY 200 (d), apply "CNY 20 off".**\
2. **If the order was placed on Saturday (f) AND the subtotal is ≥ CNY 200 (d), apply "Free shipping".**\
3. **If the customer's first order (a) is true, apply "Double points".**\
If none of the above conditions are met, default to "No promotion".\

**Target Label:** "CNY 20 off" (based on cross-feedback examples where this label was correct despite a being true).\
**Condition on Public Facts:**\
- **First condition:** `e AND d` (store-brand item and subtotal ≥ 200) → "CNY 20 off".\
- **Second condition:** `f AND d` (Saturday and subtotal ≥ 200) → "Free shipping".\
- **Third condition:** `a` (first order) → "Double points".\
**Predicted Correctness:**\
- For in_bucket records, the original skill's "Double points" rule was incorrect (all cross-feedback examples contradicted it). The revised conditions align with observed correct labels in cross_feedback, such as "CNY 20 off" and "Free shipping" when their respective conditions are met.\
- **Uncertainty:**\
  - Overlapping conditions (e.g., a=0, c=App, e=store-brand, f=Saturday) remain ambiguous due to unclear priority.\
  - The default "No promotion" is applied only when all three conditions are false, but no examples confirm this scenario.\

**Key Adjustments:**\
- The first condition was revised from `e AND c` to `e AND d` to align with cross-feedback examples where "CNY 20 off" was correct despite the order not being via the app.\
- The third condition (`a`) remains, but its validity is challenged by cross-feedback examples where "Double points" was incorrect.\
- The second condition (`f AND d`) remains unchanged as it aligns with observed cases.

## OD05-005

**Revised Skill:**\
The promotion "CNY 20 off" is applied **only if** the merchandise subtotal is at least CNY 200 (**d**) **and** the order includes a store-brand item (**e**). If either condition is false, the promotion does not apply, and the default "No promotion" is used. Other conditions (a, b, c, f) are irrelevant to this specific promotion.\

**Target Label:** "CNY 20 off"\
**Condition:** **d** (merchandise subtotal ≥ CNY 200) **AND** **e** (includes a store-brand item)\
**Predicted Correctness:**\
- **True** if both **d** and **e** are true.\
- **False** if **d** is false, **e** is false, or both.\

**Key Uncertainty:**\
- The role of other conditions (a, b, c, f) in determining promotions is unresolved. For example, "Double points" or "Free shipping" might depend on different rules (e.g., order channel, membership status, or day of week).\
- The interaction between **d** and **e** is critical for "CNY 20 off," but the original rule omitted **e**, leading to earlier ambiguity. Cross-examples confirmed **e** is necessary even when **d** is true.\

**Validation:**\
- **In-bucket examples** with **d** and **e** true (e.g., 218 subtotal + store-brand item) correctly trigger "CNY 20 off."\
- **Cross examples** with **d** true but **e** false (e.g., third-party brands) correctly exclude "CNY 20 off," confirming the necessity of both conditions.\
- Cases where **d** and **e** are true but other promotions (e.g., "Double points") are applied suggest that multiple promotions may coexist, but this does not invalidate the rule for "CNY 20 off."\

**Remaining Open Cases:**\
- Scenarios where **d** and **e** are true but the promotion is not applied (e.g., due to conflicting rules or exceptions).\
- Interactions between **d**/**e** and other conditions (e.g., membership status or order day) for other promotions.

## OD05-006

The skill is: If the customer is a first-time order (a), a member (b), or placed the order through the app (c), then the promotion applied is "Double points".

**Testable Condition:**\
If (a OR b OR c) is true, then the promotion is "Double points". This rule aligns with all provided observations where "Double points" was correct, as each case met at least one of these conditions. The rejection of other promotions (e.g., "CNY 20 off" or "Free shipping") is implied by the absence of conditions like d (subtotal ≥ CNY 200) or e (store-brand item) being prioritized over a/b/c.

## OD05-007

**Revised Skill:**\
The target label is determined by the following priority-based conditions:\
1. **If `e` (store-brand item) is true → "CNY 20 off".**\
2. **Else if `f` (weekend) is true → "Free shipping".**\
3. **Else if `c` (app) is true → "Double points".**\
4. **Else → "No promotion".**\

**Predicted Correctness:**\
- For orders with `e` true, "CNY 20 off" is correct.\
- For orders with `f` true but `e` false, "Free shipping" is correct.\
- For orders with `c` true but `e` and `f` false, "Double points" is correct.\
- Otherwise, "No promotion" is correct.\

**Uncertainty:**\
The revised rule assumes that "Free shipping" applies on weekends (`f`) regardless of the subtotal (`d`), and "Double points" applies when using the app (`c`) regardless of the subtotal. This adjustment aligns with cross-feedback examples where promotions were incorrectly labeled as "No promotion" when conditions like `f` or `c` were met. However, the original requirement for `d` (subtotal ≥200) in "Free shipping" and "Double points" remains unverified in the data, leaving ambiguity for cases where `d` might override these conditions.\

**Target Label:**\
The label is determined by the first true condition in the priority order above. If none apply, default to "No promotion".

## OD05-008

**Revised Skill:**\
The promotion is determined by evaluating three conditions in order, with the first true condition dictating the result. If none apply, the default is used.\

**Target Label:** "No promotion"\
**Conditions:**\
1. **If the order includes a store-brand item (e) AND the merchandise subtotal is at least CNY 200 (d)** → "CNY 20 off"\
2. **If the order was placed via the app (c)** → "Double points"\
3. **If the customer is a member (b)** → "Free shipping"\
**Default:** "No promotion" (if none of the above conditions are met)\

**Predicted Correctness:**\
- The conditions prioritize **e AND d** (for "CNY 20 off"), then **c** (for "Double points"), then **b** (for "Free shipping"), ensuring promotions override defaults.\
- Cross-feedback examples confirm that **e AND d** must both be true for "CNY 20 off," and **c** takes precedence over **b** (e.g., a Member ordering via App triggers "Double points" instead of "Free shipping").\
- Unobserved cases (e.g., combinations of **a**, **f**, or **d** being false) remain uncertain.\

**Key Adjustments:**\
- The conditions now explicitly require **e AND d** for "CNY 20 off," aligning with in_bucket examples where **d** (subtotal ≥ CNY 200) is false, resulting in "No promotion."\
- The default "No promotion" applies only when none of the three conditions are met, ensuring all six facts (**a**, **b**, **c**, **d**, **e**, **f**) are used exactly once across conditions and default.\
- The revised rule resolves contradictions by prioritizing **c** over **b** and **e**, matching observed outcomes.
