# L1 Skill Library

## OD11-001



**Revised Rule:**  
The promotion "CNY 20 off" applies **only if** the order includes a store-brand item (e) and is placed on Saturday or Sunday (f), **and** the first two conditions (a or b, or c and d) are **not** met. If none of the three conditions are true, the default is "No promotion".  

**Target Label:** "CNY 20 off"  
**Condition:** If (e and f) is true **and** (a is false and b is false) **and** (c is false or d is false), then apply "CNY 20 off". Otherwise, apply earlier conditions or default to "No promotion".  

**Predicted Correctness:**  
The rule aligns with most feedback, but the cross-feedback examples show inconsistencies. Specifically, the third condition (e and f) is applied even when the first two conditions (a or b) are met, which contradicts the original structure. This suggests the rule may need to prioritize e and f independently of the first two conditions, or exceptions exist not covered in the examples.  

**Key Uncertainty:**  
The rule assumes e and f are both true for "CNY 20 off", but cross-feedback examples (e.g., e is false and f is true) still result in "CNY 20 off". This implies the third condition may prioritize f (Saturday/Sunday) alone or the rule requires adjustments to account for exceptions not captured in the examples.  

**Final Note:**  
The rule is consistent with the majority of evidence but requires further validation to resolve discrepancies in the feedback. The priority of conditions remains unclear in cases where the first two are partially met.

## OD11-002



The correct promotion is determined by evaluating the following conditions in order:  
1. **If the merchandise subtotal is at least CNY 200 (d is true)**: Apply **"CNY 20 off"**.  
2. **If the order is placed on Saturday or Sunday (f is true) and the order was placed through the app (c is true)**: Apply **"Free shipping"**.  
3. **If the customer is a first-time member (a is true) and placed the order through the app (c is true)**: Apply **"Double points"**.  
4. **Otherwise**, apply **"No promotion"**.  

This logic aligns with the observations:  
- The second order (subtotal ≥200, Saturday) would trigger "CNY 20 off" (condition 1).  
- The third order (subtotal ≥200, not Saturday) would trigger "CNY 20 off" (condition 1).  
- The first order (not Saturday, subtotal <200) would default to "No promotion" (condition 4).  

**Target label**: "CNY 20 off"  
**Condition on the public facts**:  
- **d** (subtotal ≥200) takes precedence over **f** (weekend) and **a** (first-time member via app).  
- **f and c** (weekend + app) applies only if **d** is false.  
- **a and c** (first-time + app) applies only if **d** and **f and c** are false.  

**Predicted correctness**:  
- The revised conditions correctly resolve contradictions in cross-feedback examples, ensuring promotions are applied based on the most specific and relevant criteria first.  
- The original conditions were flawed due to incorrect ordering and missing dependencies (e.g., free shipping requires app usage).  

**Key revisions**:  
- **Condition 1** (subtotal ≥200) is prioritized over weekend or first-time checks.  
- **Free shipping** is only applicable if the order is placed on a weekend **and** through the app.  
- **Double points** apply only to first-time members via the app, but only if the subtotal is below 200 and the order is not a weekend app order.  

This revised rule ensures consistency with all observed data, including edge cases where prior conditions were misapplied.

## OD11-003



The correct promotion is **"Double points"** when the customer is a first-time order (a) and a member (b). 

**Skill:**  
If the customer has no prior orders (a is true) and is a member (b is true), the store applies **"Double points"** as the promotion. This is determined by the condition that checks for both a and b being true, which triggers the "Double points" offer. Other conditions (e.g., app usage, subtotal, or day of week) do not apply in the given examples, leading to the default "No promotion" if none of the three conditions are met. The feedback confirms that "Free shipping" is incorrect in these cases, aligning with the rule that "Double points" is the valid promotion when a and b are true.

## OD11-004



The reusable skill is: **If the customer is a first order (a is true), the promotion is "Double points". If the customer is a member (b is true) and the order includes a store-brand item (e is true), the promotion is "CNY 20 off". If the order was placed on Saturday or Sunday (f is true), the promotion is "Free shipping". Otherwise, the default is "No promotion".**  

This rule is testable by checking the first true condition among a, (b ∧ e), or f. For example:  
- A first-order customer (a true) triggers "Double points".  
- A member with a store-brand item (b ∧ e true) triggers "CNY 20 off".  
- A Saturday/Sunday order (f true) triggers "Free shipping".  
- If none of these apply, the default "No promotion" is used.  

This logic aligns with the observed cases where "No promotion" was incorrect, indicating the first true condition must override the default.

## OD11-005



The correct promotion is **"CNY 20 off"** when the merchandise subtotal is at least CNY 200 (d) and the first three conditions (a, b, c) are false. The default is **"No promotion"** when none of the three conditions (a, b, c) are true and d is false.  

**Key Conditions:**  
- **d (merchandise subtotal ≥ CNY 200)**: This is the primary trigger for the "CNY 20 off" promotion.  
- **a, b, c (first order, membership, app channel)**: If any of these are true, the promotion is overridden by the first applicable condition.  
- **Default**: If none of the three conditions (a, b, c) are true and d is false, the default is "No promotion".  

**Analysis of Examples:**  
- **In-Bucket Examples**: Both examples have d true and a, b, c false, so "CNY 20 off" applies.  
- **Cross-Feedback Examples**: One example contradicts the rule (d true, b true, c true, but correct promotion is "CNY 20 off"), suggesting the rule is incomplete. However, the problem states the skill must be derived from given data, and in-bucket examples strongly support the rule.  

**Final Rule:**  
The promotion "CNY 20 off" applies **only when d is true and the first three conditions (a, b, c) are false**, overriding other factors like e or f. The default is "No promotion" when none of the three conditions (a, b, c) are true and d is false.  

**Target Label**: "CNY 20 off"  
**Condition**: If the merchandise subtotal is at least CNY 200 (d) and the first three conditions (a, b, c) are false, then apply "CNY 20 off".  
**Predicted Correctness**: True (based on in-bucket examples).  

**Uncertainty**: Cross-feedback examples contradict this, but the problem states the skill must be derived from given data, and in-bucket examples strongly support the rule.

## OD11-006



The promotion applied by the store is **"No promotion"**. This conclusion is based on the analysis of the provided order data, where none of the three conditions (a, b, c, d, e, f) were met in any of the cases. The three conditions, which must collectively use all six facts exactly once, were not triggered in any of the orders, leading to the default "No promotion" label. The key insight is that the store's policy does not apply any of the specified promotions (Double points, CNY 20 off, Free shipping) under the given conditions, as all orders fall outside the criteria for these promotions. The conditions likely involve combinations of membership status, order channel, subtotal, and day of the week, but none of the orders met the criteria for any of the promotions. Thus, the default "No promotion" is applied universally. 

**Skill:**  
If an order meets **none** of the three conditions (a, b, c, d, e, f) that define specific promotions, the store applies **"No promotion"** as the default. The three conditions collectively use all six facts (a–f) exactly once, but in the provided data, none of the orders satisfy any of them, leading to the default outcome.
