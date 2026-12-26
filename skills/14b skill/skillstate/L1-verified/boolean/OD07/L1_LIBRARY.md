# L1 Skill Library

## OD07-001



Skill: If none of the conditions (a-f) are met, the default promotion is "No promotion." When all six facts are false (e.g., non-first order, non-member, web order, subtotal <200, no store-brand items, weekday), the correct label is "No promotion," not any other promotion. Submissions of "CNY 20 off" in such cases are incorrect.

## OD07-002



**Revised Skill:**  
The promotion applied is determined by the following ordered conditions:  
1. **CNY 20 off** if the order was placed via the app (c).  
2. **Free shipping** if it’s the customer’s first order (a), includes a store-brand item (e), and was placed on a weekend (f).  
3. **No promotion** otherwise.  

**Target Label:** "CNY 20 off", "Free shipping", or "No promotion" (depending on conditions).  

**Condition on Public Facts:**  
- **CNY 20 off** applies when: `c (app)` (regardless of subtotal or other factors).  
- **Free shipping** applies when: `a (first order) AND e (store-brand) AND f (weekend)`.  
- **No promotion** applies if neither of the above conditions is met.  

**Predicted Correctness:**  
- The revised conditions align with cross_feedback cases where "CNY 20 off" is applied solely based on `c (app)` (e.g., subtotal < 200).  
- "Free shipping" requires all three facts: `a`, `e`, and `f`.  
- **Uncertainty:** The original rule incorrectly tied "CNY 20 off" to `c AND d`, but cross_feedback confirms it applies only with `c`. However, this leaves `d (subtotal ≥200)` and `b (membership status)` unused, violating the requirement that all six facts are used exactly once across conditions. This inconsistency suggests either missing conditions or data anomalies.  

**Key Adjustments from Feedback:**  
- Removed `d (subtotal ≥200)` from "CNY 20 off" to match cross_feedback.  
- Excluded "Double points" as a valid label (consistent with all feedback).  
- Confirmed "Free shipping" requires `a`, `e`, and `f` (as in the revised skill).  

**Remaining Uncertainty:**  
- The unused facts `b (membership status)` and `d (subtotal ≥200)` may imply unobserved conditions or data inconsistencies. Without further evidence, their inclusion in the rules remains unresolved.

## OD07-003



**Revised Skill:**  
If the order includes a store-brand item **and** is the customer's first order, then "CNY 20 off" applies. Otherwise, if the order was placed on a weekend **and** the merchandise subtotal is at least CNY 200, then "Free shipping" applies. Otherwise, if the customer is a member **and** placed the order via the app, then "Double points" applies. If none of these conditions are met, default to "No promotion."  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:**  
- Fact **e** (store-brand item) **AND** fact **a** (first order) must both be true.  

**Predicted Correctness:**  
- The label "CNY 20 off" is correct **only if** both **e** and **a** are true. This aligns with counterexamples where the order included a store-brand item (e = true) and was the customer's first order (a = true), even when other facts like **d** (subtotal) or **f** (weekend) were false. The revised rule prioritizes **e** and **a** over other conditions, resolving conflicts in earlier examples where "CNY 20 off" was incorrectly excluded.  

**Key Adjustments from Original Skill:**  
1. **Condition Order:** The revised rule checks for "CNY 20 off" (e and a) first, ensuring it takes precedence over "Free shipping" (f and d) or "Double points" (b and c).  
2. **Fact Usage:** All six public facts (a, b, c, d, e, f) are used exactly once across the three conditions, adhering to the task constraints.  
3. **Correct Prioritization:** Counterexamples showed that the original rule incorrectly applied "Free shipping" when "CNY 20 off" should have been selected. The revised rule resolves this by prioritizing store-brand items and first-time orders.  

**Uncertainty:**  
- The revised rule assumes that the presence of a store-brand item (e) alone is sufficient for "CNY 20 off" when paired with a first order (a). However, the task does not explicitly confirm whether **e** alone (without **a**) should also trigger this promotion. This remains unobserved and requires further validation.

## OD07-004



**Skill:**  
If the merchandise subtotal is at least CNY 200, apply **Free shipping**. Otherwise, if the order was placed on Saturday or Sunday, apply **Double points**. Otherwise, if the order includes a store-brand item, apply **CNY 20 off**. If none of these conditions are met, no promotion applies.  

**Testable Condition:**  
For any order, check the conditions in this priority:  
1. **d** (subtotal ≥ CNY 200) → **Free shipping**  
2. **f** (order on weekend) → **Double points**  
3. **e** (store-brand item) → **CNY 20 off**  
If all are false, apply **No promotion**.  

**Rejection:**  
If an order with **d = true** is labeled **"No promotion"**, the submission is incorrect. Similarly, if **f = true** but **"CNY 20 off"** is submitted, it is also incorrect.

## OD07-005



**Inferred Skill:**  
The promotion "CNY 20 off" is applied if the customer's first order (a) is placed via the app (c) or on a weekend (f), or if the order includes a store-brand item (e). If none of these conditions are met, the default "No promotion" applies. However, in the provided data, all correct submissions for "CNY 20 off" occur when the first-order condition (a) is true, suggesting the promotion may prioritize a being true regardless of other factors, even if this conflicts with the strict use of all six facts.  

**Testable Condition:**  
If the customer's first order (a) is true, the label "CNY 20 off" is correct, **unless** another condition (e.g., d AND e for "Free shipping" or b AND f for "Double points") is also true and evaluated first. However, the data shows "CNY 20 off" is correct even when other conditions are false, implying a may override other factors.  

**Rejection:**  
The rule "CNY 20 off applies only when a AND c" is rejected because it fails for orders where a is true but c is false (e.g., second and fifth orders).

## OD07-006



**Revised Skill:**  
If the customer's first order (a), is a member (b), and the merchandise subtotal is at least CNY 200 (d), then apply **"Double points"**. However, this rule is **partially valid** because counterexamples exist where a, b, and d were true but the label was incorrect (e.g., orders placed on weekdays). The original condition does not explicitly include **order_day (f)**, which may influence the promotion but is not part of the current rule. Since the task requires all six facts (a–f) to be used exactly once across the three conditions, the revised rule must align with this structure. The **target label** for the in_bucket records is **"Double points"**, but the **predicted correctness** is **not universally valid** due to counterexamples. The uncertainty lies in whether **order_day (f)** or other facts should be incorporated into the conditions to resolve contradictions.  

**Target Label:** "Double points"  
**Condition on Public Facts:** a (first order), b (member), and d (subtotal ≥ CNY 200) are all true.  
**Predicted Correctness:** Correct for the in_bucket records but **not universally valid** due to counterexamples where a, b, and d were true but the label was incorrect (e.g., orders placed on weekdays).

## OD07-007



**Skill:**  
The promotion "Free shipping" is applied when the customer is a **member** (fact **b**). This is confirmed by the two observations where the submitted label "Free shipping" was correct, both involving a "Member" status. Other conditions (e.g., subtotal ≥ CNY 200, store-brand items, weekend orders) are not required for this promotion in the given cases.  

**Testable Condition:**  
If **b** (membership status is "Member") is true, the promotion **"Free shipping"** is applied. This matches the observed outcomes in the provided records.  

**Rejection:**  
If **b** is false (e.g., "Regular customer"), "Free shipping" is not triggered by this rule.

## OD07-008



**Revised Skill:**  
If the order is placed via the app (c), includes a store-brand item (e), and has a subtotal ≥ CNY 200 (d), and the customer is not a first-time order (¬a), not a member (¬b), and the order was not placed on a weekend (¬f), then the correct label is **"No promotion"**.  

**Target Label:** "No promotion"  
**Condition on Public Facts:**  
- Order placed via app (c)  
- Includes store-brand item (e)  
- Merchandise subtotal ≥ CNY 200 (d)  
- Customer is not a first-time order (¬a)  
- Customer is not a member (¬b)  
- Order not placed on a weekend (¬f)  

**Predicted Correctness:**  
- **True** for the in_bucket record (matches all conditions).  
- **Uncertain** for other cases, as counterexamples show different labels (e.g., "CNY 20 off" or "Free shipping") apply when conditions deviate (e.g., first-time order, weekend placement, or missing store-brand items).  

**Notes:**  
- The original rule is consistent with the in_bucket example but does not fully account for counterexamples where other labels are correct.  
- No new conditions are inferred; only the original rule's specific scenario is validated.  
- Other labels (e.g., "CNY 20 off," "Free shipping") may apply under unobserved conditions not tested here.
