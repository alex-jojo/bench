# L1 Skill Library

## OD03-001



The promotion applied in this instance is **"Double points"** when the customer is a first order (a is true). 

**Skill:**  
If the customer's order is their first (a is true), apply the **"Double points"** promotion. Otherwise, check for a store-brand item (e) to apply **"CNY 20 off"**, or if the order is placed on Saturday (f), apply **"Free shipping"**. If none of these conditions are met, default to **"No promotion"**. 

This rule aligns with the example where the submitted label ("CNY 20 off") was incorrect, indicating that the correct promotion for a first-order customer is "Double points." The conditions are evaluated in sequence, ensuring the first applicable rule is used.

## OD03-002



**Revised Skill:**  
The promotion applied depends on the customer's membership status (b), order day (f), and specific conditions. The correct promotion is determined as follows:  

1. **If the customer is a member (b is true)** and the order includes a store-brand item (e) **and** was placed on Saturday (f), apply **"Double points"**.  
2. **If the customer is a regular customer (b is false)** and the merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**.  
3. **If the order was placed on Saturday (f is true)**, apply **"Free shipping"**.  
4. **Default:** "No promotion" (applies when none of the above conditions are met).  

**Target Label:** "Free shipping" (applies when the order is on Saturday and no other conditions are met).  

**Public Facts Applied:** Membership status (b), store-brand item (e), Saturday day (f), and subtotal (d).  

**Predicted Correctness:**  
- "Double points" applies only when the customer is a member (b is true) and meets the store-brand/Saturday criteria.  
- "CNY 20 off" applies only when the customer is a regular (b is false) and the subtotal is ≥ CNY 200.  
- "Free shipping" applies when the order is on Saturday (f is true), regardless of other factors.  
- "No promotion" is correct when none of the above conditions are met.  

**Uncertainty:**  
- The original rule failed to explicitly define "Free shipping" as a promotion for Saturday orders, leading to mismatches in cross-feedback examples.  
- "Free shipping" was not addressed in the original conditions, but the feedback indicates it is applicable when the order is on Saturday.  

**Key Adjustments:**  
- Added a condition for "Free shipping" when the order is placed on Saturday (f is true), ensuring it is applied before other conditions.  
- Membership status (b) now explicitly determines eligibility for "Double points" and "CNY 20 off".  
- The default ("No promotion") remains valid for cases where none of the other conditions apply.  

**Final Note:**  
The revised rule aligns with cross-feedback examples by prioritizing Saturday orders for "Free shipping" and explicitly defining promotions based on membership status and order day. This addresses the missing "Free shipping" condition while maintaining the original logic for other promotions.

## OD03-003



The revised skill is as follows:  

**Target Label**: "CNY 20 off"  
**Conditions**:  
1. **If d (merchandise subtotal ≥ CNY 200) and f (order day is Saturday)**, apply **"CNY 20 off"**.  
2. **If b (membership status is "Member")**, apply **"Double points"**.  
3. **If e (order includes a store-brand item)**, apply **"Free shipping"**.  
**Default**: "No promotion".  

**Predicted Correctness**:  
- **Condition 1** is valid for the in_bucket cases (d and f true), as "CNY 20 off" is the only consistent promotion when both conditions are met.  
- **Condition 2** applies when membership status is "Member" (b true) and subtotal is below CNY 200, as shown in cross_feedback examples.  
- **Condition 3** applies when e is true (store-brand item) and other conditions are false, though this is less consistent in the data.  

**Uncertainty**:  
- The third condition (e → "Free shipping") is less reliable due to mixed outcomes in cross_feedback. However, the first two conditions (d/f and b) are robust and align with the in_bucket and cross_feedback data.  

**Final Rule**:  
If the order meets **d and f**, apply **"CNY 20 off"**. If **b** is true, apply **"Double points"**. If **e** is true, apply **"Free shipping"**. Otherwise, apply **"No promotion"**.

## OD03-004



The store's promotion logic must be restructured to align with cross-feedback data, which contradicts the original conditions. The original logic incorrectly prioritized "a OR b" (first order or membership) as the first condition, but cross-feedback examples show that when this condition is true, the correct promotion is not "Double points" but "CNY 20 off" or "Free shipping". This indicates the conditions are misordered or misapplied. 

**Revised Rule**:  
Promotions are applied in the order of **c OR d** (app or subtotal ≥ 200 CNY) → **"CNY 20 off"**, followed by **e OR f** (store-brand item or Saturday/Sunday) → **"Free shipping"**, and finally **a OR b** (first order or membership) → **"Double points"**. If none apply, the default is **"No promotion"**.  

**Target Label**: "No promotion"  
**Condition**:  
- **"CNY 20 off"** applies if **c OR d** is true (after ruling out earlier conditions).  
- **"Free shipping"** applies if **e OR f** is true (after ruling out earlier conditions).  
- **"Double points"** applies if **a OR b** is true (after ruling out earlier conditions).  

**Predicted Correctness**:  
- **"CNY 20 off"** is correct when **c OR d** is true (e.g., app order or subtotal ≥ 200 CNY).  
- **"Free shipping"** is correct when **e OR f** is true (e.g., store-brand item or Saturday/Sunday).  
- **"Double points"** is correct when **a OR b** is true (e.g., first order or membership), but cross-feedback data suggests this is rarely the case.  

**Key Uncertainty**:  
- The original logic's prioritization of "a OR b" is invalid, as cross-feedback data shows it is often overridden by "c OR d" or "e OR f".  
- The in-bucket records are consistent with the revised rule, but the cross-feedback data indicates that the store's promotions are applied in a different order than originally described.  

**Final Rule**:  
Promotions are applied in the order:  
1. **c OR d** → "CNY 20 off"  
2. **e OR f** → "Free shipping"  
3. **a OR b** → "Double points"  
Default: "No promotion"  

This revised rule aligns with cross-feedback data, where "CNY 20 off" and "Free shipping" take precedence over "Double points" when applicable.

## OD03-005



The correct promotion for the given order is **"CNY 20 off"** when the customer is a **Member (b)** and placed the order through the **App (c)**. This is determined by evaluating the conditions in order: 

1. **First order (a) and weekend (f)** → "Free shipping" (if met).  
2. **Member (b) and App (c)** → "CNY 20 off" (if met).  
3. **Store-brand item (e) and subtotal ≥ CNY 200 (d)** → "Double points" (if met).  
4. **Default** → "No promotion".  

In the in_bucket example, the customer is a **Member (b)** and used the **App (c)**, meeting the second condition, so the promotion is **"CNY 20 off"**. However, cross-feedback examples show that when the **store-brand item (e)** and **subtotal ≥ CNY 200 (d)** are also met, the promotion may override the second condition. For instance, in a case where the customer is a **Member (b)**, used the **App (c)**, and the order includes a **store-brand item (e)** with a **subtotal ≥ CNY 200 (d)**, the correct promotion is **"Double points"**. This indicates that the third condition (e and d) takes precedence over the second condition (b and c) when both are met.  

**Target label**: "CNY 20 off"  
**Condition**: If the customer is a **Member (b)** and placed the order through the **App (c)**, the promotion is **"CNY 20 off"**.  
**Predicted correctness**: True (based on in_bucket example) but may be overridden by other conditions (e and d) in some cases.  

**Note**: The rule is validated by the in_bucket example but requires further refinement to account for overlapping conditions (e and d) that may override the second condition.

## OD03-006



The revised skill is: **If the customer is a member (b) and placed the order through the app (c), then apply "Double points" as the promotion.**  

**Target label:** "Double points"  
**Condition on public facts:** (b and c)  
**Predicted correctness:** True  

**Explanation:**  
The original rule correctly identifies that membership (b) and app usage (c) are the primary conditions for "Double points." However, cross-feedback examples show that when these two facts are true, the promotion may not always be "Double points," indicating potential conflicts with other conditions. Despite this, the in_bucket example (member, app, Saturday, subtotal < 200, store-brand item) confirms "Double points" as correct. The feedback examples where "Double points" was incorrect likely involve additional factors not explicitly addressed in the conditions, such as order day (f) or subtotal (d). However, the problem specifies that conditions are evaluated in order, and the first true condition (b and c) should override others. Thus, the rule remains valid for the given facts, with unobserved cases (e.g., when other conditions apply) left open.  

**Key Considerations:**  
- The in_bucket example directly validates the rule.  
- Cross-feedback examples where "Double points" was incorrect likely involve other conditions (e.g., d or f) being true, but these are not part of the first condition.  
- The problem explicitly states that conditions are evaluated in order, so (b and c) takes precedence over other conditions.

## OD03-007



The promotion applied is **"Free shipping"** when the order is placed on **Saturday or Sunday (f)** or includes a **store-brand item (e)**. The conditions are evaluated in order, and the first true condition determines the promotion. 

**Skill:**  
If the order is placed on Saturday or Sunday (f) or includes a store-brand item (e), then the promotion is **"Free shipping"**. 

**Testable Condition:**  
If **f (order placed on Saturday/Sunday)** is true **or** **e (order includes a store-brand item)** is true, then the promotion is **"Free shipping"**. 

This condition aligns with the examples where "Free shipping" was correct, including cases where the order was placed on weekends (f) or included store-brand items (e), even when other factors like membership status (b) or subtotal (d) were not met. The default "No promotion" applies only when none of these conditions are true.

## OD03-008



**Revised Skill:**

The correct promotion is determined by evaluating the following conditions in order:

1. **If the customer is a Member (b) and the order includes a store-brand item (e)**, apply **"Double points"**.  
2. **If the order is placed through the app (c)**, apply **"CNY 20 off"**.  
3. **If the order is placed on Saturday or Sunday (f)**, apply **"Free shipping"**.  

**Target Label:** "No promotion"  
**Condition:** None of the three conditions (b & e, c, f) are met.  
**Predicted Correctness:** True (based on in_bucket examples and cross_feedback contradictions).  

**Key Insights:**  
- The original conditions were flawed, as evidenced by cross_feedback contradictions. For example, "CNY 20 off" applies when the order is placed through the app (c), regardless of the subtotal.  
- "Free shipping" applies when the order is placed on Saturday or Sunday (f), even if the order does not include a store-brand item.  
- The revised conditions prioritize app-channel promotions and weekend placements, aligning with the observed correct promotions in cross_feedback examples.  

**Final Answer:**  
The store applies **"No promotion"** when none of the three conditions (Member + store-brand item, app channel, or weekend placement) are met.
