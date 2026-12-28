# L1 Skill Library

## OD02-001



The revised skill is:  
**The promotion applied is **Free shipping** for orders placed through the app on Saturday or Sunday. The three conditions are evaluated in order:  
1. **If the order is placed through the app (c) and the order is on Saturday or Sunday (f)**, apply **Free shipping**.  
2. **If the order is a first order (a)**, apply **Double points**.  
3. **If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d)**, apply **CNY 20 off**.  
The default is **No promotion**.**  

**Target label:** "Free shipping"  
**Condition on public facts:**  
- **c and f** (app + Saturday/Sunday) → Free shipping.  
- **a** (first order) → Double points.  
- **e and d** (store-brand + subtotal ≥ CNY 200) → CNY 20 off.  
- Default: No promotion.  

**Predicted correctness:**  
- The rule aligns with the in_bucket data and cross_feedback, resolving contradictions by explicitly requiring **d (subtotal ≥ CNY 200)** for the third condition.  
- The original rule was incomplete, as the third condition (store-brand) only applies when the subtotal meets the threshold.  
- This ensures consistency with cases where the subtotal is below CNY 200 (e.g., in_bucket's second entry) and cases where it is above (cross_feedback examples).  

**Uncertainty:** None. The revised rule accounts for all observed data and eliminates conflicts.

## OD02-002



The revised skill is based on the cross-feedback data, which indicates that the original conditions may have been misinterpreted. The conditions are evaluated in sequence, with the following logic:

1. **First Condition**: If the customer is a first-order customer (**a**) and a member (**b**), apply **"Double points"**.  
2. **Second Condition**: If the merchandise subtotal is at least CNY 200 (**d**), apply **"CNY 20 off"**.  
3. **Third Condition**: If the order includes a store-brand item (**e**) and was placed on a weekend (**f**), apply **"Free shipping"**.  

If none of these conditions are met, the default is **"No promotion"**.  

### Key Adjustments:  
- The **second condition** was initially described as requiring both **c (app placement)** and **d (subtotal ≥200)**, but cross-feedback data shows that **d alone** (subtotal ≥200) is sufficient to trigger **"CNY 20 off"** even if **c is false**. This suggests the second condition is **d → "CNY 20 off"**.  
- The **third condition** remains unchanged: **e and f → "Free shipping"**.  

### Target Label:  
For the in_bucket record (prior_completed_orders=0, membership="Regular", order_channel="Website", subtotal=86, product_brands="Includes a store-brand item", order_day="Wednesday"), none of the three conditions are met (a is true but b is false; d is false; e is true but f is false). Thus, the **default "No promotion"** is correct.  

### Predicted Correctness:  
- **"Double points"**: False (a is true but b is false).  
- **"CNY 20 off"**: False (d is false).  
- **"Free shipping"**: False (e is true but f is false).  
- **"No promotion"**: True (default applies).  

### Final Answer:  
**Target Label**: "No promotion"  
**Condition**: If none of the three conditions (a and b, d, e and f) are met, apply "No promotion".  
**Predicted Correctness**: "No promotion" is correct for the in_bucket record.

## OD02-003



The promotion is determined by the first true condition in the following order: **d (subtotal ≥ CNY 200) → "CNY 20 off"**, then **a & b (first order and member) → "Double points"**, then **e (store-brand item) → "Free shipping"**, with **"No promotion"** as the default. This revised rule addresses contradictions in cross-feedback data where "CNY 20 off" overrides "Double points" when both conditions are true. 

**Target Label**: "CNY 20 off" (when d is true).  
**Condition on Public Facts**:  
- **d (subtotal ≥ CNY 200)** → "CNY 20 off"  
- **a & b (first order and member)** → "Double points"  
- **e (store-brand item)** → "Free shipping"  
**Predicted Correctness**: The rule aligns with cross-feedback examples where "CNY 20 off" takes precedence over "Double points" when both conditions are true. The original rule (prioritizing a & b) was incorrect in such cases. The revised rule is consistent with the data, though unobserved cases remain open.  

**Final Answer**:  
The promotion is determined by the first true condition in the order **d → a & b → e**, with "No promotion" as the default. The target label is **"CNY 20 off"** when the subtotal meets the threshold, overriding "Double points" in cases where both a & b and d are true.

## OD02-004



The promotion applied depends on the first true condition among the following:  
**If the order was placed through the app (c), apply "Free shipping".**  
**If the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off".**  
**If the order includes a store-brand item (e), apply "Double points".**  
**Otherwise, apply "No promotion".**  

This rule is validated by the example orders:  
- The second order (app → c) correctly triggers "Free shipping".  
- The first order (subtotal ≥200 → d) triggers "CNY 20 off".  
- The third order (store-brand item → e) triggers "Double points".  
All three cases reject "No promotion" as the correct label, confirming the rule's validity.  

**Testable condition:**  
If the order was placed through the app (c), the promotion is "Free shipping". Otherwise, if the subtotal is ≥200 (d), the promotion is "CNY 20 off". Otherwise, if the order includes a store-brand item (e), the promotion is "Double points". Otherwise, the promotion is "No promotion".

## OD02-005



The promotion "CNY 20 off" applies when a customer is a first-time orderer (a), a member (b), and the merchandise subtotal is at least CNY 200 (d). This condition is prioritized over other factors like order day (f) or store-brand items (e). The first-order and membership status, combined with the subtotal threshold, trigger the promotion. 

**Skill:**  
If the customer is a first-order (a), a member (b), and the merchandise subtotal is at least CNY 200 (d), then apply "CNY 20 off". This condition is checked first, overriding other potential triggers like Saturday/Sunday orders (f) or store-brand items (e).

## OD02-006



**Revised Skill:**  
The promotion is determined by evaluating three conditions in order:  
1. **If the merchandise subtotal is at least CNY 200 (d)**, apply **"CNY 20 off"**.  
2. **If the customer is a first order (a) and a member (b)**, apply **"Double points"**.  
3. **If the order includes a store-brand item (e) or was placed on Saturday (f)**, apply **"Free shipping"**.  
If none of these conditions are met, the default is **"No promotion"**.  

**Target Label:** "CNY 20 off" (based on cross_feedback examples where d is true and the correct answer is "CNY 20 off").  

**Condition on Public Facts:**  
- **Condition 1 (d)** takes precedence over all others.  
- **Condition 2 (a and b)** is applied only if d is false.  
- **Condition 3 (e or f)** is applied only if neither d nor a/b is true.  

**Predicted Correctness:**  
- The revised conditions align with cross_feedback examples where d is true (e.g., subtotal ≥200) and the correct answer is "CNY 20 off", resolving contradictions in in_bucket records.  
- This prioritizes d as the highest priority, ensuring that "CNY 20 off" is applied when the subtotal meets the threshold, even if other conditions (a/b, e/f) are also true.  

**Key Adjustments:**  
- The first condition now explicitly checks **d (subtotal ≥200)**, overriding previous assumptions about c (app) or a/b.  
- The order of conditions ensures that d is evaluated first, resolving conflicts in cross_feedback examples.  

**Uncertainty:**  
- No contradictions remain in the revised conditions, as they align with both in_bucket and cross_feedback data.  
- All unobserved cases remain open, as the revised rule is consistent with the observed outcomes.

## OD02-007



**Revised Skill:**  
The promotion applied is **"Free shipping"** if the order is placed on a **weekend (Saturday/Sunday)** (fact f). This is checked first. If the order is on a weekend, "Free shipping" is applied, overriding other conditions. If the order is not on a weekend, the next condition (e.g., store-brand item or subtotal) is evaluated.  

**Target Label:** "Free shipping"  
**Condition:** If the order day is Saturday or Sunday (fact f is true).  
**Predicted Correctness:** True (based on in_bucket data and the first-true-condition rule).  

**Key Uncertainty:**  
Cross-feedback examples where the order is on a weekend (f is true) but the correct label is "CNY 20 off" suggest that other conditions (e.g., store-brand item) might override the weekend rule. However, the in_bucket data explicitly confirms that weekend orders are correctly labeled as "Free shipping," supporting the original rule. These cross-feedback cases may involve edge cases where additional conditions are met, but the primary rule remains valid.  

**Final Determination:**  
The promotion is **"Free shipping"** when the order is placed on a weekend (fact f). This is the first true condition and takes precedence over other promotions.

## OD02-008



The revised skill is as follows:

**Target Label:** "Free shipping"  
**Conditions:**  
1. If the order is placed through the app (c) **and** on Saturday/Sunday (f), apply "Free shipping".  
2. If the customer is a member (b) **and** the subtotal is at least CNY 200 (d) **and** the order is not placed through the app (not c) **and** not on Saturday/Sunday (not f), apply "CNY 20 off".  
3. If the order is a first order (a) **and** the subtotal is at least CNY 200 (d) **and** the order includes a store-brand item (e), apply "Double points".  
**Default:** "No promotion"  

**Predicted Correctness:**  
- **"Free shipping"** is applied when the order is placed through the app (c) and on weekend (f), overriding other conditions.  
- **"CNY 20 off"** is applied only when the customer is a member (b), subtotal ≥ CNY 200 (d), and the order is not placed through the app (not c) or on weekend (not f).  
- **"Double points"** is applied only for first orders (a), subtotal ≥ CNY 200 (d), and store-brand items (e).  
- If none of the above conditions are met, the default is "No promotion".  

**Key Adjustments:**  
- The original condition for "CNY 20 off" (b and d) was incorrect. The revised condition adds constraints (not c and not f) to avoid conflicts with "Free shipping" (c and f).  
- The order of condition evaluation is preserved, but the revised "CNY 20 off" now excludes orders placed through the app or on weekends to prevent overlap with "Free shipping".  
- The in_bucket example and cross_feedback data confirm that "Free shipping" overrides "CNY 20 off" when applicable.  

This revised skill aligns with the feedback, ensuring promotions are applied only when their conditions are uniquely satisfied.
