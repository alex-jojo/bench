# L1 Skill Library

## OD04-001



The skill is: **"CNY 20 off" applies only when the order is placed via the app (c) and the merchandise subtotal is at least CNY 200 (d). If either condition is unmet, the promotion does not apply, defaulting to "No promotion."**  

**Testable condition**: If an order is placed via the app (c) **AND** the merchandise subtotal is ≥ CNY 200 (d), then "CNY 20 off" is applied. Otherwise, "No promotion" is correct.  

**Counterexample**: In the provided records, neither order meets both c and d (first order: c=false, d=true; second order: c=true, d=false). Thus, "CNY 20 off" is invalid, and "No promotion" is correct. Rejection of "CNY 20 off" in these cases aligns with this rule.

## OD04-002



**Skill:**  
If an order has a merchandise subtotal of at least CNY 200 **and** includes a store-brand item, the promotion applied is **"CNY 20 off"**. This condition takes precedence over other promotions like "Double points" or "Free shipping" when evaluated in the correct order.  

**Testable Condition:**  
When the order's merchandise subtotal (d) is ≥ CNY 200 **and** includes a store-brand item (e), the promotion is **"CNY 20 off"**, regardless of other factors like membership status (b), order day (f), or channel (c).  

**Rejection:**  
The label **"Double points"** is incorrect in this case because the triggering condition for "CNY 20 off" (d AND e) is met first, overriding any other potential promotions.

## OD04-003



**Skill:**  
If the order is the customer's first (a is true) **and** the order was placed via the app (c is true), then "Double points" applies. Otherwise, if the subtotal is ≥ CNY 200 (d is true) **and** the order includes a store-brand item (e is true), then "CNY 20 off" applies. Otherwise, if the order was placed on a weekend (f is true) **and** the customer is a member (b is true), then "Free shipping" applies. If none of these conditions are met, the default is "No promotion."  

**Testable Condition:**  
The label "Free shipping" is correct **only if** the customer is a member (b is true) **and** the order was placed on a weekend (f is true). In the provided example, neither b nor f is true, so "Free shipping" is incorrectly applied.

## OD04-004



The promotion applied when any of the following conditions are met in order:  
1. **First order (a)** **AND** includes a store-brand item (e) → **Double points**  
2. **Merchandise subtotal ≥ CNY 200 (d)** **AND** includes a store-brand item (e) → **CNY 20 off**  
3. **Order placed on weekend (f)** **AND** via app (c) → **Free shipping**  
Default: **No promotion**  

**Testable condition**:  
If the order is the customer's first (a) and includes a store-brand item (e), **Double points** is applied. If this condition is met, the label **"Double points"** is correct. Rejection of **"No promotion"** confirms this rule.

## OD04-005



**Revised Skill Inference:**  
The promotion applied depends on the following ordered conditions:  
1. **If the customer is a first-time order (a = true) AND placed the order via the app (c = true),** the promotion is **"Free shipping"**.  
2. **If the order includes a store-brand item (e = true) OR the customer is a member (b = true),** the promotion is **"Double points"**.  
3. **If the merchandise subtotal is at least CNY 200 (d = true) AND the order was not placed on a weekend (f = false),** the promotion is **"CNY 20 off"**.  
**Default:** **"No promotion"** applies if none of the above conditions are met.  

**Target Label:**  
The submitted label is determined by the first true condition among the above rules.  

**Predicted Correctness:**  
- The **in_bucket** example matches the rule: d = true (subtotal ≥200), e = false, f = false, a = true (first-time order), c = false (placed via Website) → **"CNY 20 off"** is correct.  
- **Counterexamples** like the one with e = true (store-brand item) and b = true (member) prioritize condition 2, resulting in **"Double points"** (consistent with the rule).  
- The **fifth counterexample** (d = true, e = false, f = false, a = true, c = true, b = false) triggers condition 1 (a = true and c = true) → **"Free shipping"** is predicted, but the observed label was **"No promotion"**, indicating a contradiction. This suggests **unmodeled interactions** (e.g., membership status, order channel, or prior orders) are overriding the conditions.  

**Uncertainty:**  
The revised rule aligns with most observed cases but fails to explain the fifth counterexample. This indicates that **additional factors** (not explicitly included in the current conditions) may influence the promotion selection, such as **membership status (b)** or **order channel (c)**. The current conditions do not account for these facts, which are required by the task structure to be used exactly once across the three conditions.  

**Key Insight:**  
The rule is incomplete because it does not incorporate all six facts (a–f) as required. The fifth counterexample highlights a missing interaction where **a = true and c = true** are overridden by other unmodeled factors, likely involving **b** or **c**. To resolve this, the conditions must be restructured to include **a, b, and c** in the logic, ensuring all six facts are used exactly once.

## OD04-006



**Revised Skill:**  
The promotion "Double points" is applied only when the order includes a store-brand item (e = true) **and** the order was not placed via the app (c = false). Other conditions, such as the order channel (c) and subtotal (d), override or modify the promotion when e is true.  

**Target Label:** "Double points"  
**Condition on Public Facts:**  
- If e is true **and** c is false (order not via app), then "Double points" is correct.  
- If e is true **and** c is true (order via app), the promotion may be "Free shipping" or "No promotion" depending on other factors (e.g., subtotal or membership status).  

**Predicted Correctness:**  
The original rule (e = true → "Double points") is **inconsistent** with counterexamples where e = true but the correct label is "No promotion" or "Free shipping." This indicates that e alone is insufficient, and additional conditions (e.g., c, d, or b) must be evaluated.  

**Remaining Uncertainty:**  
The exact interaction between e and other facts (e.g., c, d, or b) is unclear. Counterexamples show that "Double points" is not always applied when e = true, but the revised rule prioritizes e and c as key factors. Further data would clarify the full hierarchy of conditions.

## OD04-007



**Skill:**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday or Sunday), then the promotion "Free shipping" is applied.  

**Testable Condition:**  
When **e** (store-brand item) is true **and** **f** (weekend order) is true, the label "Free shipping" is correct. This condition is prioritized over others and uses facts **e** and **f**. The remaining facts (**a, b, c, d**) are used in the other two conditions, ensuring all six facts are uniquely applied across the three conditions.  

**Rejection Note:**  
If **e** or **f** is false, "Free shipping" is not triggered, and the next conditions or default are evaluated.

## OD04-008



The skill is: **"If the customer is not a first-time order (a is false), or not a member (b is false), or the order does not include a store-brand item (e is false), or the order was not placed on a weekend (f is false), then the promotion is 'No promotion'."**  

This rule is supported by the examples, where in all cases at least one of these conditions is false, leading to the default "No promotion" being applied. The rule excludes other promotions by ensuring none of the three conditions (involving combinations of a, b, e, f) are met. If any of these four factors are false, the promotion defaults to "No promotion."
