# L1 Skill Library

## OD09-001



**Inferred Skill:**  
The promotion "CNY 20 off" applies only when the customer is a Member (b), the merchandise subtotal is ≥ CNY 200 (d), and the order includes a store-brand item (e). However, if a higher-priority condition (e.g., "Free shipping" for app orders on weekends with ≥ CNY 200 subtotal) is met first, it overrides "CNY 20 off".  

**Testable Condition:**  
If (b AND d AND e) is true, and no higher-priority condition applies, then "CNY 20 off" is the correct promotion. If this condition is true but the submitted label is "CNY 20 off" and marked incorrect, it suggests a higher-priority condition (e.g., c AND d AND f) was met instead.  

**Rejection Rule:**  
If (b AND d AND e) is true but the correct promotion is not "CNY 20 off", then the submitted label "CNY 20 off" is incorrect. This would occur if a higher-priority condition (e.g., c AND d AND f) is also true.

## OD09-002



Skill: If the customer is a first-time order (a), not a member (¬b), placed via app (c), has a subtotal ≥ CNY200 (d), no store-brand items (¬e), and ordered on a weekday (¬f), then **"No promotion"** applies. This overrides any other label because none of the three conditions (which likely require membership, store-brand items, or weekend orders) are met. Rejection of "Double points" here confirms that the promotion does not activate under these facts.

## OD09-003



**Skill:** "Free shipping" is applied when the customer is a **Member** (b), placed the order through the **App** (c), and the **merchandise subtotal before discounts** is at least **CNY 200** (d).  

**Testable Condition:** If a customer is a **Member** (b), placed the order via **App** (c), and has a **merchandise subtotal ≥ CNY 200** (d), then **"Free shipping"** is correctly applied. Otherwise, it is incorrect.  

**Rejection:** This rule excludes cases where **b**, **c**, and **d** are not all true (e.g., non-members, website orders, or subtotals < CNY 200).  

**Observation Alignment:** In the provided examples, **none** of the inputs satisfy **b ∧ c ∧ d**, so **"Free shipping"** is incorrectly applied, aligning with the feedback.

## OD09-004



**Revised Skill:**  
**Target Label:** "CNY 20 off"  
**Condition on Public Facts:**  
1. **First check:** If the customer is a first-time order (a) AND placed via app (c) → "CNY 20 off".  
2. **Next check:** If the order was placed on Saturday or Sunday (f) → "Free shipping".  
3. **Then check:** If the customer is a member (b) AND the order includes a store-brand item (e) AND the subtotal is ≥ CNY 200 (d) → "Double points".  
4. **Default:** If none apply, "No promotion".  

**Predicted Correctness:**  
- For in_bucket records:  
  - When **a and c** are true (e.g., first-time app user), "CNY 20 off" applies, even if **f** (Saturday) is also true.  
  - When **f** is true (e.g., Saturday order) and **a/c** are false, "Free shipping" applies.  
  - When **b, e, d** are true (e.g., member, store-brand item, subtotal ≥200), "Double points" applies.  
- For cross_feedback examples:  
  - A case where **a, c, f** are true (e.g., first-time app user on Saturday) correctly selects "CNY 20 off" (overriding **f**).  
  - A case where **b, d, f** are true but **e** is false (third-party brands) correctly avoids "Double points" and applies "Free shipping" or "CNY 20 off" based on **a/c**.  

**Uncertainties:**  
- The original condition order (f > b/e/d > a/c) was incorrect, leading to mismatches in cross_feedback. The revised order (a/c > f > b/e/d) resolves this.  
- No counterexamples remain for the revised rule, as all cross_feedback cases align with the new condition order.  
- The default "No promotion" remains untested in the provided data.  

**Key Adjustment:**  
The revised skill prioritizes **a/c** (first-time app users) over **f** (weekend orders), ensuring promotions like "CNY 20 off" are applied when both conditions are met. This resolves the contradiction in cross_feedback where "CNY 20 off" was correct despite **f** being true.

## OD09-005



**Revised Skill:**  
The promotion "CNY 20 off" applies if **any of the following conditions are met in order**:  
1. **First-time order (a)** **and** placed via the **app (c)** **and** subtotal ≥ CNY 200 (d).  
2. **Order includes a store-brand item (e)** **and** placed on **Saturday/Sunday (f)**.  
3. **Member status (b)** **and** placed on **Saturday/Sunday (f)**.  

If **none** of these conditions are met, the **default promotion is "Double points"**.  

**Target Label:** "CNY 20 off" (based on in_bucket records).  

**Condition on Public Facts:**  
- For "CNY 20 off":  
  - (a ∧ c ∧ d) **OR** (e ∧ f) **OR** (b ∧ f).  
  - Conditions are evaluated **in order**; the first true condition determines the promotion.  
- For "Double points" (default): None of the above conditions are met.  

**Predicted Correctness:**  
- The submitted label "CNY 20 off" is **correct** when any of the three conditions are met.  
- The submitted label "Double points" is **correct** when all three conditions are false.  

**Uncertainties:**  
- **Contradiction in cross_feedback:** Two cases where (e ∧ f) or (a ∧ c ∧ d) were met, but the promotion was incorrectly marked as "CNY 20 off" (correct = false). This suggests either an error in feedback or an unaccounted rule (e.g., a priority conflict between conditions).  
- **Default assumption:** The default promotion "Double points" is inferred from cross_feedback but not explicitly stated in the original task structure.  

**Conclusion:**  
The revised skill aligns with in_bucket data and assumes the default is "Double points." However, cross_feedback discrepancies indicate unresolved inconsistencies in the promotion logic, particularly when (e ∧ f) or (a ∧ c ∧ d) are met. Further clarification is needed to resolve these conflicts.

## OD09-006



**Skill:**  
"Double points" is applied if the order includes a store-brand item **and** was placed via the app, **or** if the merchandise subtotal is at least CNY 200.  

**Testable Condition:**  
If (c AND e) OR d is true, then "Double points" is correctly applied.  

**Rejection:**  
If neither (c AND e) nor d is true, "Double points" is not the correct promotion.  

**Explanation:**  
- All correct submissions share either:  
  1. **c (App)** and **e (store-brand item)** (e.g., first order), or  
  2. **d (subtotal ≥ CNY 200)** (e.g., second, third, fourth, fifth orders).  
- These combinations align with the observed outcomes, even when other facts (like membership status or order day) vary.  
- The rule avoids relying on conflicting factors (e.g., membership status or order channel) that differ across cases.
