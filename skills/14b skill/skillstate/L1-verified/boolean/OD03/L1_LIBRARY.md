# L1 Skill Library

## OD03-001



**Revised Skill:**  
If the order includes a store-brand item (e) **and** was placed on a weekend (f), the promotion is **"Double points"**. However, this rule is contradicted by some cross_feedback examples where e and f are true but the correct label was not "Double points."  

**Target Label:** "Double points" (when e and f are true)  
**Condition on Public Facts:** e (store-brand item) **and** f (weekend order)  
**Predicted Correctness:** Confirmed in the in_bucket example (e and f true, submission "CNY 20 off" marked incorrect). Contradicted in cross_feedback examples where e and f are true but the correct label was not "Double points."  

**Uncertainties:**  
- The original rule (e and f → "Double points") conflicts with cross_feedback data.  
- No clear alternative conditions are consistently supported by the data.  
- The default promotion (if all conditions are false) remains undefined in the examples.  

**Conclusion:** The rule "e and f → 'Double points'" holds in some cases but is not universally valid based on the feedback. Further analysis is needed to reconcile contradictions.

## OD03-002



**Skill:**  
If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off". If the order was placed on Saturday or Sunday (f), apply "Free shipping". If the customer is a first-time app user (a AND c), apply "Double points". Otherwise, default to "No promotion".  

**Testable Condition:**  
When **d AND e** are true, the correct promotion is "CNY 20 off", not "Double points". This aligns with the feedback where "Double points" was submitted but marked incorrect for cases meeting **d AND e** (e.g., first input). The rejection of "Double points" confirms that **d AND e** takes precedence over other conditions.

## OD03-003



**Reusable Skill:**  
The promotion "Free shipping" applies **only if** the order was placed via the app **and** the merchandise subtotal is at least CNY 200. If either condition is unmet (e.g., order via Website, or subtotal < CNY 200), "Free shipping" is not applicable.  

**Testable Condition:**  
If the order was placed via the app **AND** the merchandise subtotal is ≥ CNY 200, then "Free shipping" is correct. Otherwise, it is incorrect.  

**Counterexample Check:**  
In the provided inputs, both orders were placed via Website (c = false) despite meeting d (subtotal ≥ 200) and f (Saturday). Since c is false, "Free shipping" is not triggered, aligning with the correct outcome of "No promotion." This confirms the rule holds.  

**Unresolved Alternatives:**  
Other promotions (e.g., "CNY 20 off" or "Double points") may depend on different combinations of facts (e.g., store-brand items, membership status), but the rule for "Free shipping" is uniquely tied to app usage and subtotal.

## OD03-004



**Skill:**  
If the order is a first-time order (a) and placed on a weekend (f), or includes a store-brand item (e) and is placed on a weekend (f), or is placed via the app (c) with a subtotal of at least CNY 200 (d), the promotion is **Free shipping** or **CNY 20 off** depending on the condition order. If none apply, the default is **No promotion**.  

**Testable Condition:**  
- **If (a AND f) is true**, the promotion is **Free shipping** (applies to first and fifth orders).  
- **If (e AND f) is true**, the promotion is **Free shipping** (applies to second order).  
- **If (c AND d) is true**, the promotion is **CNY 20 off** (applies to third order).  
- **If none of the above**, the default **No promotion** is used.  

**Rejection:**  
The submitted label "No promotion" is incorrect in all cases where at least one of the above conditions is met. For example, the fourth order (a= true, e= true) lacks a weekend or app/subtotal conditions, so it would default to "No promotion," but the feedback indicates this is incorrect, suggesting unresolved alternatives (e.g., a new condition like (a AND e) → "Double points"). However, the current rule fits the majority of cases.

## OD03-005



**Skill:**  
If the customer is a member (b) and placed the order via the app (c), apply "CNY 20 off" **before** checking other conditions. If not, check if it's the customer's first order (a) **and** the subtotal is at least CNY 200 (d) for "Double points". If neither, check if the order includes a store-brand item (e) **or** was placed on a weekend (f) for "Free shipping". If none apply, use "No promotion".  

**Testable Condition:**  
Submitted label "CNY 20 off" is correct **if and only if** the customer is a member (b) **and** placed the order via the app (c), and this condition is evaluated **before** other conditions.  

**Rejection Note:**  
This rule excludes labels like "Double points" or "Free shipping" in cases where b and c are true, as the first applicable condition takes precedence.

## OD03-006



**Revised Skill:**  
The label "Double points" applies when the customer is a first-time member (a), is a member (b), placed the order via the app (c), and the order includes a store-brand item (e). This combination of **a, b, c, and e** triggers "Double points." If any of these facts is false, the rule does not apply, and other conditions or the default must be evaluated.  

**Target Label:** "Double points"  
**Condition on Public Facts:**  
- a (first order) AND b (member) AND c (app) AND e (includes store-brand item)  

**Predicted Correctness:**  
The revised condition aligns with the in_bucket example (where all four facts were true and "Double points" was correct). However, it contradicts cross_feedback examples where **a, b, c** were true but **e** was false, resulting in promotions like "CNY 20 off" or "Free shipping." This suggests that **e** is a critical factor, but the original rule omitted it.  

**Uncertainty:**  
The revised rule may still be incomplete, as cross_feedback shows that promotions like "CNY 20 off" or "Free shipping" can occur even when **a, b, c** are true (but **e** is false). Additional conditions involving **d** (merchandise subtotal) or **f** (order day) may be required to fully resolve conflicts. For example, "Free shipping" might apply when **d ≥ 200**, and "CNY 20 off" when **e is false** and **d < 200**. However, the provided data does not confirm these patterns definitively.  

**Conclusion:**  
The revised condition for "Double points" is **a, b, c, and e**, but further validation is needed to account for cases where **e** is false or **d** and **f** influence promotions.

## OD03-007



The skill is: **"Free shipping" applies if the order was placed on a weekend (f), or if the order includes a store-brand item and the subtotal is at least CNY 200 (d AND e), or if the customer is a member (b) or a first-time order placed via the app (a AND c).** 

**Testable condition:**  
If **f** is true, or **d AND e** are true, or **(a AND c) OR b** is true, then the label "Free shipping" is correct. Otherwise, the default "No promotion" applies.  

**Rejection:**  
If the submitted label is not "Free shipping" when any of the above conditions are met, it is incorrect.

## OD03-008



**Revised Skill:**  
The correct promotion is determined by evaluating these ordered conditions:  

1. **CNY 20 off** applies if the order was placed via the app **and** on a weekend (f), **regardless of subtotal**.  
2. **Double points** applies if the order includes a store-brand item **and** was placed on a weekend (f), **regardless of subtotal or membership status**.  
3. **Free shipping** applies if it is a first-time order **and** on a weekend (f), **regardless of subtotal**.  
4. **No promotion** is applied if none of the above conditions are met.  

**Target Label:** "No promotion"  
**Condition for "No promotion":** None of the three conditions (1, 2, or 3) are met.  

**Predicted Correctness:**  
- The revised conditions align with counterexamples where promotions were applied despite subtotal < CNY 200 (e.g., "Double points" on CNY 86 or "CNY 20 off" via app on weekends).  
- Membership status (b) is excluded from **Double points** and **Free shipping** conditions, as counterexamples show promotions applied to "Regular customers" (non-members).  
- The **order of conditions** is critical: "CNY 20 off" (condition 1) takes precedence over "Double points" (condition 2) if both apply (e.g., app + weekend + store-brand item).  

**Uncertainty:**  
- The **role of subtotal (d)** is fully removed, which may conflict with the original task’s emphasis on d as a key factor. However, counterexamples confirm promotions applied regardless of d.  
- **Free shipping** (condition 3) may require additional constraints (e.g., excluding non-weekend orders) to resolve discrepancies in counterexamples where it was incorrectly applied.  
- The interaction between **order channel** (c) and **product brands** (e) remains unexplored, though current conditions prioritize weekend (f) as the sole determinant.  

**Key Takeaway:** The revised skill prioritizes **weekend (f)** and **order channel (c)** for promotions, with **first-time orders (a)** and **store-brand items (e)** as secondary triggers. Subtotal (d) and membership status (b) are excluded in most cases due to counterexamples.
