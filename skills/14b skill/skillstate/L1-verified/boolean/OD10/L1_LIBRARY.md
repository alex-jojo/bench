# L1 Skill Library

## OD10-001



**Revised Skill:**  
The correct promotion is determined by the following ordered conditions:  
1. **If the customer is a first-time order (a) and is a Member (b),** the promotion is **"CNY 20 off"**.  
2. **If the order was placed via the app (c) and the merchandise subtotal is at least CNY 200 (d),** the promotion is **"Free shipping"**.  
3. **If the order includes a store-brand item (e) and was placed on Saturday or Sunday (f),** the promotion is **"No promotion"**.  
If none of these conditions apply, the default is **"No promotion"**.  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:** (a AND b)  
**Predicted Correctness:** Confirmed in cases where the customer is a first-time order (a) and a Member (b), regardless of other factors.  

**Key Uncertainties:**  
- The original rule omitted membership status (b) and first-time order (a), which are critical in some counterexamples (e.g., when b is true, "CNY 20 off" overrides "Free shipping").  
- The revised conditions align with cross_feedback examples where (a AND b) leads to "CNY 20 off," but further validation is needed for edge cases involving overlapping facts (e.g., when multiple conditions apply).

## OD10-002



The testable condition is: **"Double points" is the correct promotion only if the customer is a Member (b), the order includes a store-brand item (e), and the order was placed on Saturday or Sunday (f).** If any of these three conditions are not met, "Double points" is not the correct promotion. 

This rule explains why all submissions of "Double points" in the provided records were marked as incorrect:  
- **Order 1** lacks **b** (membership is "Regular customer").  
- **Order 2** lacks **e** (third-party brands only).  
- **Order 3** lacks **f** (placed on Wednesday).  
- **Order 4** lacks **e** (third-party brands only) and **f** (placed on Wednesday).  

Thus, the submission of "Double points" was incorrect in all cases because the required combination of **b**, **e**, and **f** was never fully satisfied.

## OD10-003



**Skill:**  
"Free shipping" is applied **only if** the customer is a **Member** (b is true) **and** the order subtotal is at least CNY 200 (d is true). If the customer is **not** a Member (b is false), even with a high subtotal and app placement (c), "Free shipping" does **not** qualify.  

**Testable Condition:**  
If **b is false**, then "Free shipping" is **not** the correct promotion, regardless of **c** or **d**.  

**Counterexample Check:**  
In the given records, **b is false** (membership is "Regular customer"), so "Free shipping" is invalid. The correct promotion would be "No promotion" unless another condition (e.g., **e** or **f**) applies, which it does not in these cases.  

**Unresolved Alternatives:**  
If **b is true** and **d is true**, "Free shipping" may apply, but this requires further validation with cases where **b** is true.

## OD10-004



**Revised Skill:**  
The promotion is determined by evaluating the following conditions in order:  

1. **If the merchandise subtotal is at least CNY 200 (d), includes a store-brand item (e), AND the customer is a member (b)**, apply **"CNY 20 off"**.  
2. **If the customer is a first-time order (a) AND a member (b)**, apply **"Double points"**.  
3. **If the order was placed via the app (c) AND on a weekend (f)**, apply **"Free shipping"**.  

If none of the above conditions are met, the default is **"No promotion"**.  

**Target Label:**  
The correct label depends on the first true condition in the above order.  

**Predicted Correctness:**  
- For cases where **d, e, and b** are true, **"CNY 20 off"** is correct.  
- For cases where **a and b** are true but **d, e, or b** are false, **"Double points"** is correct.  
- For cases where **c and f** are true but **d, e, a, or b** are false, **"Free shipping"** is correct.  
- Otherwise, **"No promotion"** applies.  

**Uncertainties:**  
- The revised rule now includes **membership status (b)** in the first condition, resolving mismatches where non-members triggered incorrect promotions.  
- The order of conditions ensures **"CNY 20 off"** overrides **"Double points"** when applicable, and **"Free shipping"** applies only when no higher-priority conditions are met.  
- Unobserved scenarios (e.g., **c and f** with **d and e** true but **b** false) remain untested.  

**Key Adjustments:**  
- **Condition 1 now requires membership (b)** to apply **"CNY 20 off"**, aligning with feedback where non-members (e.g., "Regular customer") did not qualify for this promotion.  
- **Condition 2 (Double points)** is only triggered if **a and b** are true, excluding non-members.  
- **Condition 3 (Free shipping)** applies only when **c and f** are true and no higher-priority conditions are met.  

This revision resolves prior conflicts by explicitly tying **"CNY 20 off"** to membership and prioritizing conditions logically.

## OD10-005



**Revised Skill:**  
Apply "CNY 20 off" if the customer is a first-time order (a), is a member (b), and the merchandise subtotal is at least CNY 200 (d).  

**Target Label:** "CNY 20 off"  

**Condition on Public Facts:**  
If all of the following are true:  
- The customer has zero prior completed orders (a),  
- The membership status is "Member" (b),  
- The merchandise subtotal before discounts and excluding shipping is ≥ CNY 200 (d),  
then "CNY 20 off" is applied.  

**Predicted Correctness:**  
- **True** when a, b, and d are all true (as in the in_bucket examples).  
- **False** if any of a, b, or d is false (e.g., non-member, non-first order, or subtotal < CNY 200, as seen in counterexamples).  

**Uncertainties:**  
- The rule does not account for other potential conditions (e.g., store-brand items or weekend orders) since the first condition takes precedence.  
- Cases where a, b, and d are true but other factors (e.g., e or f) are also present are not explicitly tested, but the original rule remains valid as no contradictions were observed.  

**Conclusion:**  
The revised rule aligns with the observed examples and counterexamples, confirming that "CNY 20 off" is correctly applied only when a, b, and d are all true. The cross_feedback counterexample (subtotal < CNY 200) supports the rule’s validity, as the promotion is not applied in such cases.

## OD10-006



**Revised Skill:**  
The correct label is **"No promotion"** when none of the three promotion conditions are met. The three conditions are:  
1. **Double points**: If the customer is a first-time order (a) OR a member (b), placed the order via the app (c), and the subtotal is ≥ CNY 200 (d).  
2. **Free shipping**: If the order includes a store-brand item (e) and was placed on a weekend (f).  
3. **CNY 20 off**: If the subtotal is ≥ CNY 200 (d) and the order includes a store-brand item (e).  

**Target Label:** "No promotion"  
**Condition:** None of the above three conditions are satisfied.  
**Predicted Correctness:** Confirmed by all in_bucket records (correct label "No promotion") and the cross_feedback counterexample (where "CNY 20 off" was incorrectly submitted due to missing app channel (c)).  

**Uncertainty:**  
- The exact combination of facts for "Double points" and "Free shipping" may vary slightly, but the key exclusion in the counterexample (missing app channel for "CNY 20 off") aligns with the revised conditions.  
- No definitive evidence exists to distinguish between "Free shipping" and "CNY 20 off" in cases where both conditions (e and f, or e and d) are met. However, the observed data supports the current mapping.
