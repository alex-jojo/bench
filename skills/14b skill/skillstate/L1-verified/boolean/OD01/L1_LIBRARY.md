# L1 Skill Library

## OD01-001



**Revised Skill:**  
The promotion "CNY 20 off" is **excluded** only when **all three** of the following are true:  
1. The customer is a **Member** (b = true),  
2. The order is placed via **App** (c = true),  
3. The **merchandise subtotal is ≥ CNY 200** (d = true).  

**Target Label:** "CNY 20 off" is excluded under the above condition.  

**Predicted Correctness:**  
- **True** for inputs where b, c, and d are all true (e.g., first two in_bucket records).  
- **False** for inputs where the condition is not fully met (e.g., third in_bucket record, where c = false or d = false).  

**Uncertainty:**  
- The rule does not clarify what happens when the condition is not met (e.g., d = false). The data shows "CNY 20 off" is also excluded in such cases, but this could be due to other untested conditions (e.g., e or f) or the default promotion.  

**Default Behavior:**  
If the condition (b, c, d all true) is not met, the default promotion (e.g., "No promotion" or another label) applies, but this is not explicitly defined in the current data.  

**Key Insight:**  
The original rule correctly excludes "CNY 20 off" when b, c, and d are all true. However, the exclusion in other cases (e.g., d = false) may depend on other factors not fully captured by the current rule.

## OD01-002



**Skill:**  
If the customer is a Member (b) and the order was placed on a weekend (f), but not via the app (¬c), then the promotion "Double points" is **not** applicable. The correct promotion in this scenario is likely "No promotion" because the required conditions for "Double points" (e.g., using the app, first order, or meeting subtotal thresholds) are unmet.  

**Testable Condition:**  
When the submitted label is "Double points", it is incorrect if:  
- The customer is a Member (b = true),  
- The order was placed on a weekend (f = true),  
- The order was not placed via the app (c = false),  
- The order is not the customer’s first (a = false),  
- The subtotal is below CNY 200 (d = false),  
- The order contains no store-brand items (e = false).  

**Rejection Rule:**  
The label "Double points" is rejected in cases where the order channel is not the app (¬c) and the subtotal is below CNY 200 (¬d), even if the customer is a Member (b) and the order was placed on a weekend (f).

## OD01-003



**Inferred Skill:**  
"Free shipping" applies **only if** the order was placed via the app (c), the merchandise subtotal is at least CNY 200 (d), **and** the order includes a store-brand item (e). If **any** of these three conditions are unmet, "Free shipping" is not applicable.  

**Testable Condition:**  
If (c AND d AND e) is true, then "Free shipping" is correct. If any of c, d, or e is false, "Free shipping" is incorrect.  

**Counterexample Check:**  
In the second order, c (app), d (subtotal ≥200), and f (weekend) are true, but **e** (store-brand item) is false. Thus, "Free shipping" is incorrectly applied, confirming the rule.  

**Unresolved Alternatives:**  
Other promotions (e.g., "CNY 20 off" or "Double points") may apply under different combinations of conditions, but this rule specifically addresses "Free shipping" based on c, d, and e.

## OD01-004



The skill is: If the customer is a **Member** (b) and the order includes a **store-brand item** (e), apply **Double points**. If the order was placed via the **App** (c) on a **weekend** (f), apply **CNY 20 off**. Otherwise, default to **No promotion**.  

This rule explains the feedback:  
- In both cases, **b** (Member) and **c** (App) are true, but **d** (subtotal ≥ CNY 200) is false.  
- The first observation includes **e** (store-brand item), triggering **Double points**.  
- The second observation lacks **e** but has **f** (weekend), triggering **CNY 20 off**.  
- The submitted "No promotion" was incorrect because the conditions for promotions were met.  

Rejection of "No promotion" is valid when **b** and **e** or **c** and **f** are true.

## OD01-005



The promotion "CNY 20 off" is applied when **any of the following conditions are met in order**:  
1. **The customer’s first order (a) OR the order was placed on a weekend (f)**.  
2. **The merchandise subtotal is at least CNY 200 (d) OR the order includes a store-brand item (e)**.  
3. **The customer is a Member (b) AND placed the order via the app (c)** (default fallback if none of the above apply).  

If none of these conditions are met, the default is **"No promotion"**.  

This rule aligns with all provided observations, where "CNY 20 off" was correctly applied when either the first/weekend condition (1) or the subtotal/store-brand condition (2) was satisfied. Condition (3) remains untested in the data.

## OD01-006



**Skill:**  
If the customer is a Member (b) and the order includes a store-brand item (e), then the promotion applied is "Double points".  

**Testable Condition:**  
When **b = true** (Membership status is "Member") **AND** **e = true** (order includes a store-brand item), the label **"Double points"** is correct. This rule holds across all provided observations, regardless of other factors like order day, subtotal, or channel.  

**Rejection Note:**  
This rule excludes other labels (e.g., "CNY 20 off", "Free shipping", "No promotion") in cases where **b** and **e** are both true.

## OD01-007



**Revised Skill:**  
For any order, the promotion is determined by evaluating the following conditions in sequence:  
1. **If the order includes a store-brand item (e)**, apply **Double points**.  
2. **If the order was placed on a weekend (f)**, apply **Free shipping**.  
3. **If the customer is a member (b)**, apply **CNY 20 off**.  
4. **Otherwise**, apply **No promotion**.  

**Target Label:** "Free shipping" (from the in_bucket record).  
**Condition on Public Facts:** The order was placed on a weekend (f).  

**Predicted Correctness:** The rule is **partially supported**. The in_bucket record aligns with the rule (f = true → "Free shipping"), but cross_feedback reveals contradictions. For example:  
- Orders with **f = true** (weekend) but **e = true** (store-brand item) or **c = true** (app) sometimes fail to trigger "Free shipping," suggesting the presence of higher-priority conditions (e.g., "Double points" or "CNY 20 off") may override "Free shipping" when multiple conditions apply.  
- Some counterexamples involve **f = true** but **b = false** (non-member) yet "CNY 20 off" is applied, which contradicts the rule unless other unaccounted facts (e.g., subtotal ≥ CNY 200) are involved.  

**Uncertainties:**  
- The priority of conditions (e.g., whether "Double points" or "CNY 20 off" overrides "Free shipping") is unclear.  
- The role of **d** (subtotal ≥ CNY 200) and **a** (first order) in promotion logic remains unexplored.  
- Some counterexamples suggest the rule may not fully capture interactions between **f** (weekend), **e** (store-brand), and **b** (membership).  

**Conclusion:** The revised rule prioritizes weekend placement (f) for "Free shipping" but requires further refinement to resolve contradictions in cases where multiple conditions (e.g., e, b, or d) are met. Additional data or clarification on condition precedence is needed.
