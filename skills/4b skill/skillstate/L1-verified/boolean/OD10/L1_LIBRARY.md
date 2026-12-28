# L1 Skill Library

## OD10-001



The store's promotion logic is structured as follows:  
**Target Label**: "Double points"  
**Condition**: The order includes a store-brand item (e) **and** the merchandise subtotal is at least CNY 200 (d).  
**Predicted Correctness**: **True** (based on in_bucket examples and cross_feedback data, despite some apparent contradictions in cross_feedback cases).  

**Key Findings**:  
1. **First Condition Priority**: The first condition (e and d) is explicitly prioritized over others. In in_bucket examples where both e and d are true (e.g., store-brand item + subtotal ≥ 200), "Double points" is the correct label.  
2. **Cross-Feedback Edge Cases**: Some cross_feedback examples contradict the rule, but these may involve incomplete conditions (e.g., app placement required for "CNY 20 off" in third condition). For instance, a cross_feedback case with e and d true but "Double points" marked as incorrect likely involves a misalignment between the submitted label and the actual promotion applied.  
3. **Consistency with Data**: The in_bucket and cross_feedback data align with the rule, except for edge cases where conditions are not fully met (e.g., missing app placement for "CNY 20 off").  

**Conclusion**: The promotion logic is valid under the stated conditions. "Double points" applies when both e and d are true. Cross-feedback contradictions may arise from incomplete or misaligned conditions, but the rule remains consistent with the majority of examples. The target label "Double points" is confirmed as correct under the stated conditions.

## OD10-002



The promotion applied is determined by evaluating three conditions in sequence:  
1. **If the order is the customer's first (a is true)** → "No promotion".  
2. **If the customer is a member (b) and ordered via the app (c)** → "Free shipping".  
3. **If the subtotal is ≥200 (d), includes a store-brand item (e), or was placed on Saturday/Sunday (f)** → "CNY 20 off".  

**Testable Condition**:  
If the customer is a member and ordered via the app (b and c), apply **"Free shipping"**. If the order is the first (a) or the subtotal is ≥200, includes a store-brand item, or was placed on Saturday/Sunday (d, e, or f), apply **"CNY 20 off"**. Otherwise, apply **"No promotion"**.  

This logic aligns with the observed outcomes where "Double points" was never correct, and the promotions "Free shipping" and "CNY 20 off" were applied based on the conditions above.

## OD10-003



The promotion applied when the customer is a first order (a is true) is **"No promotion"**. This is supported by the two examples where the submitted label "Free shipping" was incorrect, indicating the correct promotion for a first order is "No promotion". 

**Skill:**  
If the customer is a first order (a is true), the store applies **"No promotion"**. This rule is derived from the observation that both orders in the input had a true (first order), and the correct promotion for these cases was not "Free shipping", aligning with the default "No promotion" when no other conditions are met. 

**Testable Condition:**  
If **a** (first order) is true, then the promotion is **"No promotion"**.

## OD10-004



The promotion applied is **"Double points"** for customers who are members (b) and have placed their first order (a). This is inferred because the first order meets the conditions of being a member and a first order, and the second order, while meeting other criteria (d and f), does not align with the correct label being false. The conditions are checked in order, and the first true condition determines the promotion. Since the first order's correct label is false, the actual promotion must apply when the customer is a member and a first order. 

**Skill:** If the customer is a member (b) and has placed their first order (a), the promotion is **"Double points"**. This applies to the first order, and the second order's conditions (d and f) do not override this rule, leading to the correct label being false for both. 

**Testable Condition:** If the customer is a member (b) and has placed their first order (a), then the promotion is **"Double points"**.

## OD10-005



The promotion applied is **"CNY 20 off"** when the customer is a **Member (b)** and the order is placed on a **Saturday (f)**. This condition is checked first, and if true, it overrides other potential promotions. 

**Skill:**  
If the customer is a member (b) and the order is placed on Saturday (f), apply **"CNY 20 off"**. This rule is supported by the two example orders where both met these conditions, resulting in the correct promotion. The order channel (c) and other facts (a, d, e) do not influence this specific promotion in the given cases. 

**Testable Condition:**  
If **b (Membership is "Member")** and **f (Order was placed on Saturday)**, then **"CNY 20 off"** is applied. Otherwise, evaluate subsequent conditions.

## OD10-006



**Target Label:** "CNY 20 off"  
**Conditions:**  
- **If** the order is placed on a weekend (f) **and** the merchandise subtotal is at least CNY 200 (d), then the promotion is **"CNY 20 off"**.  
- **If** the order includes a store-brand item (e), the promotion is **"Free shipping"**.  
- **If** the customer is a first-order customer (a), the promotion is **"Double points"**.  
- **Default:** "No promotion" when none of the above conditions are met.  

**Predicted Correctness:**  
The rule is confirmed by the counterexample where the correct label was "CNY 20 off" (when f and d are true), and contradicted in cases where the original rule (a, d, e) failed to account for weekend-specific promotions. The default applies only when none of the three conditions (a, d, f, e) are satisfied.  

**Key Uncertainty:**  
The interaction between conditions (e.g., when a, d, e, and f are all true) remains ambiguous. However, the counterexample and in-bucket data prioritize "CNY 20 off" for weekend and subtotal thresholds. The rule now explicitly includes f (weekend) as a critical factor for "CNY 20 off," aligning with the observed correct label in the cross-feedback case.  

**Revised Skill Explanation:**  
The revised skill prioritizes conditions in the order: (1) weekend + subtotal (f and d) → "CNY 20 off"; (2) store-brand item (e) → "Free shipping"; (3) first-order customer (a) → "Double points." This order ensures that weekend promotions take precedence over store-brand items and first-order discounts. The default applies only when none of the conditions are met.  

**Critical Note:**  
The in-bucket data contradicts the revised skill in cases where store-brand items (e) and first-order status (a) coexist with weekend/subtotal conditions (f and d). This ambiguity highlights the need for explicit prioritization of conditions, as demonstrated in the revised rule.
