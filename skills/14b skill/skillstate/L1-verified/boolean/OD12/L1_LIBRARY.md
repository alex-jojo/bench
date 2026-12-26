# L1 Skill Library

## OD12-001



**Revised Skill:**  
The promotion "CNY 20 off" is **applied only when** the customer is a **Member** (b = true). This condition **overrides** the merchandise subtotal (d) and other factors.  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:**  
1. **b = true** (Member).  
2. If **b = false** (non-member), "CNY 20 off" is **not applied**, regardless of other conditions (d, e, f).  

**Predicted Correctness:**  
- **Consistent** with the in_bucket records (both had b = false, so "CNY 20 off" was correctly excluded).  
- **Contradicts** the original rule requiring both b and d, but aligns with cross_feedback examples where "CNY 20 off" was applied for members (b = true) even with d = false (e.g., subtotal = 86).  
- **Uncertainty** remains about whether the original rule (b and d) was misapplied or if the cross_feedback reflects valid exceptions (e.g., promotions for members regardless of subtotal).  

**Notes:**  
- The revised rule prioritizes membership (b) over other conditions, resolving inconsistencies in the original skill.  
- Other promotions (e.g., "Free shipping") depend on unresolved conditions not addressed here.

## OD12-002



**Revised Skill:**  
The correct promotion is determined by checking the following conditions in order:  
1. **"CNY 20 off"** applies if the order includes a store-brand item **and** the subtotal is ≥ CNY 200 (d and e).  
2. If not, **"Double points"** applies if it’s the customer’s first order, they are a member, and the order was placed via the app (a, b, c).  
3. If neither applies, **"Free shipping"** is applied only if the order was placed on a weekend (f).  
4. If none of the above, the default is **"No promotion"**.  

**Target Label:** "Free shipping"  
**Condition:** Only if the order was placed on a weekend (f) **and** neither (d and e) nor (a, b, c) are true.  

**Predicted Correctness:**  
- In the in_bucket records, "Free shipping" is **incorrect** in cases where (d and e) or (a, b, c) are true, even if the order was placed on a weekend.  
- The original rule incorrectly prioritized weekend checks, leading to mismatches. The revised rule ensures higher-priority conditions (d and e, then a, b, c) override weekend-based promotions.  

**Uncertainty:**  
- Cases where (f) is true but (d and e) or (a, b, c) are also true remain unobserved. The revised rule assumes (d and e) and (a, b, c) take precedence, but this has not been tested in all combinations.

## OD12-003



**Inferred Skill:**  
If the customer is a Member **or** the order includes a store-brand item, then a promotion is applied (not "No promotion"). Otherwise, no promotion applies.  

**Testable Condition:**  
When **b (Membership is "Member")** is true **OR** **e (order includes a store-brand item)** is true, the promotion is **not** "No promotion". If both are false, the default "No promotion" applies.  

**Validation Against Records:**  
- All four records have **b = true** or **e = true**, so the promotion is not "No promotion" (matches the feedback that "No promotion" was incorrect).  
- Counterexample: An order where **b = false** and **e = false** would trigger "No promotion".  
- This rule uses **b** and **e** (two of the six facts), aligning with the structure where three conditions collectively use all six facts (e.g., **b OR e** as Condition 1, **a AND f** as Condition 2, **c AND d** as Condition 3).

## OD12-004



**Skill:**  
Apply "CNY 20 off" if **any one of the following is true**:  
1. The customer is a **Member** (fact **b**),  
2. The merchandise subtotal is **at least CNY 200** (fact **d**),  
3. The order was placed on a **Saturday or Sunday** (fact **f**).  

**Testable Condition:**  
If **b OR d OR f** is true, the label "CNY 20 off" is correct. Otherwise, the default "No promotion" applies.  

**Explanation:**  
All examples where "CNY 20 off" is correct (and the only conflicting case where **b** is false) include **at least one of b, d, or f** being true. The promotion is applied when **any single** of these conditions is met, aligning with the observed outcomes. This rule excludes cases where **b, d, and f** are all false (e.g., a non-member, non-weekend order with subtotal < CNY 200).

## OD12-005



**Inferred Skill:**  
If the customer is a first-time order (a), is a member (b), and placed the order via the app (c), then "Double points" is applied.  

**Testable Condition:**  
When **a AND b AND c** are all true, the label **"Double points"** is correct. This rule is supported by the observation where all three facts (a, b, c) were true, and the correct label was "Double points". Other facts (d, e, f) may be part of alternative conditions but are not required for this rule.  

**Rejection Note:**  
This rule excludes other labels (e.g., "CNY 20 off", "Free shipping", "No promotion") when **a AND b AND c** are true. Counterexamples would require cases where **a AND b AND c** are true but the correct label differs.

## OD12-006



**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply "Free shipping".  

**Testable Condition:**  
When **c** (order via app) **AND** **d** (subtotal ≥ CNY 200) are both true, the label "Free shipping" is correct. This condition must be the first in the ordered list of three conditions to override other rules.  

**Counterexample Check:**  
- If **c** or **d** is false (e.g., order via web or subtotal < CNY 200), "Free shipping" should not apply.  
- If another condition (e.g., **e** or **f**) is true and precedes this rule, it would override "Free shipping", but this case shows that **c AND d** takes precedence here.  

**Unresolved Alternatives:**  
Other promotions (e.g., "Double points" or "CNY 20 off") may depend on different fact combinations, but no conflicting data is provided to rule out this condition.

## OD12-007



**Revised Skill:**  
The promotion is determined by evaluating three conditions in the following order:  
1. **Double points** applies if the order includes a store-brand item (e) **and** the customer is **not** a first-time orderer (¬a).  
2. **CNY 20 off** applies if the customer is a Member (b), **regardless of the order day** (f).  
3. **Free shipping** applies if the order subtotal is ≥CNY200 (d) **and** the order was placed via the app (c).  
4. If none apply, the default is **No promotion**.  

**Target Label:** "CNY 20 off" (as confirmed by cross_feedback examples where this label was correctly applied despite conflicting conditions).  

**Condition on Public Facts:**  
- **CNY 20 off** now depends **only on membership status (b)**, not requiring the order day (f). This resolves discrepancies in cross_feedback where "CNY 20 off" was applied to non-weekend orders.  
- **Free shipping** requires **both d (subtotal ≥200) and c (app)**, as in the original structure.  
- **Double points** remains tied to **e (store-brand item)** and **¬a (not first-time)**.  

**Predicted Correctness:**  
- **True** for cases where:  
  - A store-brand item is present and the customer has prior orders → "Double points".  
  - The customer is a Member (b) → "CNY 20 off" (even on weekdays).  
  - Subtotal ≥200 and app → "Free shipping".  
- **False** for cases where the original rule (CNY 20 off requiring f) incorrectly applied promotions.  

**Uncertainties:**  
- The revised rule assumes **CNY 20 off** is applied **only** based on membership (b), but this contradicts the original task structure’s requirement that each fact (a–f) is used exactly once. If **f (weekend)** is no longer used, the task structure is violated.  
- Cases where **CNY 20 off** is applied to **non-Members** (e.g., "Regular customer") remain unobserved and unresolved.  

**Key Conflict:**  
Cross_feedback examples show "CNY 20 off" applied to non-weekend orders (f = false), requiring the condition to drop the weekend dependency. However, this leaves **f (weekend)** unused in the conditions, violating the original task’s structure. The revised rule prioritizes correctness over strict adherence to the task’s fact-usage constraints.
