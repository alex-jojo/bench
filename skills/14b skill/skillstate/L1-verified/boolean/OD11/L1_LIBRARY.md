# L1 Skill Library

## OD11-001



**Revised Skill:**  
The promotion applied depends on the following conditions evaluated in order:  
1. **If the customer’s first order (a) and merchandise subtotal is ≥ CNY 200 (d)** → **Free shipping**.  
2. **If the customer is a member (b) and placed the order through the app (c)** → **Double points**.  
3. **If the order includes a store-brand item (e) and was placed on Saturday/Sunday (f)** → **No promotion**.  
Default: **CNY 20 off**.  

**Target Label:**  
For the submitted label **"CNY 20 off"**, it is **incorrect** if any of the three conditions above are met.  

**Predicted Correctness:**  
- **Condition 1 (a AND d):** Triggers **Free shipping**, making "CNY 20 off" incorrect.  
- **Condition 2 (b AND c):** Triggers **Double points**, making "CNY 20 off" incorrect.  
- **Condition 3 (e AND f):** Triggers **No promotion**, making "CNY 20 off" incorrect.  

**Uncertainties:**  
- The original rule’s condition 2 (e AND f → No promotion) conflicts with some cross_feedback examples where "CNY 20 off" was correct despite e and f being true. This suggests the condition for **No promotion** may require additional constraints (e.g., excluding orders with specific subtotal or membership status). However, without further data, this remains uncertain.  

**Conclusion:**  
The revised rule aligns with the in_bucket examples but requires further validation to resolve contradictions in cross_feedback. The current conditions prioritize **Free shipping** > **Double points** > **No promotion** > **CNY 20 off**.

## OD11-002



**Revised Skill:**  
If the order includes a store-brand item (e) **and** the merchandise subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"**, **regardless of the order channel (c)**. However, if the order was placed via the app (c) **and** the subtotal is below CNY 200 (d is false), the promotion defaults to **"No promotion"**. Membership status (b) and order day (f) are unobserved in this analysis and may influence other conditions.  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:**  
- **e (store-brand item)**  
- **d (subtotal ≥ CNY 200)**  

**Predicted Correctness:**  
- When **e** and **d** are true, the promotion is **"CNY 20 off"**, overriding other rules.  
- If **d** is false (e.g., subtotal < CNY 200), the promotion defaults to **"No promotion"** even if **e** is true.  
- The role of **c (order channel)** and other facts (b, f) remains unobserved in this dataset.  

**Uncertainty:**  
- The cross_feedback shows contradictions where **"CNY 20 off"** was applied via the website (c false) or when **e** was false. These suggest that the current condition (e + d) may not fully capture all promotion rules.  
- The fact that **"No promotion"** was correctly applied in a case where **e**, **d**, and **c** were all true indicates that other unobserved factors (e.g., membership status, order day) might override the rule.  

**Rationale:**  
The revised condition prioritizes **e** and **d** as the primary triggers for **"CNY 20 off"**, aligning with the in_bucket records where **e** and **d** were true but **c** was false. However, the cross_feedback highlights inconsistencies that may require incorporating **c**, **b**, or **f** into the condition hierarchy. The current rule is incomplete without resolving these ambiguities.

## OD11-003



**Skill:**  
"Free shipping" applies **only if** the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item. If either condition is unmet, "Free shipping" is not applicable.  

**Testable Condition:**  
If the merchandise subtotal (d) is **less than CNY 200** **or** the order lacks a store-brand item (e), then "Free shipping" is **incorrect**.  

**Counterexample Check:**  
In the provided inputs, both orders had a subtotal of CNY 86 (d = false) and third-party brands only (e = false). Thus, "Free shipping" was correctly rejected, aligning with the "No promotion" default. This rule excludes other promotions (e.g., "Double points" or "CNY 20 off") unless their specific conditions are met.

## OD11-004



**Skill:**  
If the order was placed through the app (c), the merchandise subtotal is at least CNY 200 (d), and the order includes a store-brand item (e), then the promotion is "Free shipping."  

**Testable Condition:**  
When **c (App)**, **d (>= CNY 200)**, and **e (store-brand item)** are all true, the correct promotion is **"Free shipping"**, not "No promotion." This condition overrides the default and applies regardless of membership, prior orders, or weekend placement.  

**Rejection:**  
If the submitted label is "No promotion" when **c AND d AND e** are true, the submission is incorrect.

## OD11-005



**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact d), then the promotion "CNY 20 off" is applied.  

**Testable Condition:**  
When **d** is true (merchandise subtotal ≥ CNY 200), the label "CNY 20 off" is correct. This holds even if other facts (e.g., a, b, c, e, f) vary, as seen in the two observations where **d** was true and the correct label was "CNY 20 off" in both cases.  

**Rejection Note:**  
If **d** is false (subtotal < CNY 200), the promotion "CNY 20 off" is not applicable, regardless of other conditions.

## OD11-006



The promotion "No promotion" is applied when the customer is not a member (b is false), the order is not placed through the app (c is false), the merchandise subtotal is less than CNY 200 (d is false), the order does not include a store-brand item (e is false), or the order is not placed on a weekend (f is false). This condition encompasses all the observed cases where "No promotion" was correctly applied, as none of the other promotion criteria were met.
