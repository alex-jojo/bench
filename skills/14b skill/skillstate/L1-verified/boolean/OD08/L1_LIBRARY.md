# L1 Skill Library

## OD08-001



**Revised Skill:**  
The promotion "CNY 20 off" is applied **if** the order was placed through the app (c). This is the sole condition for this promotion.  

**Target Label:** "CNY 20 off"  
**Condition on Public Facts:**  
- The order was placed through the app (c = true).  

**Predicted Correctness:**  
- If c is true, the promotion is correctly applied.  
- If c is false, the promotion is not applied.  

**Key Evidence:**  
- Cross_feedback entries where "CNY 20 off" was correctly applied even when d (subtotal ≥ CNY 200) and f (weekend order) were false, but c (app placement) was true.  
- In_bucket example where c was false, and the promotion was excluded, confirming c as the sole condition.  

**Unresolved Alternatives:**  
- Other promotions (e.g., "Free shipping" or "Double points") may apply under different conditions, but "CNY 20 off" strictly depends on c.  
- The original rule requiring c, d, and f was contradicted by feedback showing the promotion applied with c alone.  

**Conclusion:**  
The revised condition for "CNY 20 off" is **c = true**. All prior claims about d and f are invalidated by the evidence.

## OD08-002



**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (d), the promotion is **"Free shipping"**. If the order includes a store-brand item (e), the promotion is **"CNY 20 off"**. Otherwise, the promotion is **"No promotion"**. **"Double points"** is never the correct label in these cases.  

**Testable Condition:**  
- **If d is true**, the correct label is **"Free shipping"**.  
- **If e is true**, the correct label is **"CNY 20 off"**.  
- **Otherwise**, the correct label is **"No promotion"**.  
- **"Double points"** is never the correct label when the above conditions are evaluated in order.  

**Rejection:**  
The label **"Double points"** is excluded for all cases where d or e are true, and in other cases, the default "No promotion" applies.

## OD08-003



**Skill:**  
The promotion is determined by evaluating three conditions in sequence:  
1. **Double points** applies if the customer is a first-time order (a) **and** is a member (b).  
2. **CNY 20 off** applies if the order was placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d).  
3. **Free shipping** applies if the order includes a store-brand item (e) **and** was placed on a weekend (f).  
If none apply, **No promotion** is the default.  

**Testable Condition:**  
- **Submitted label "Free shipping" is incorrect** when either:  
  - The customer is a first-time order and member (a ∧ b) → "Double points" takes precedence.  
  - The order was placed via the app with a subtotal ≥ CNY 200 (c ∧ d) → "CNY 20 off" takes precedence.  
  - The order includes a store-brand item and weekend placement (e ∧ f) **but** the earlier conditions (a ∧ b or c ∧ d) are also true, overriding "Free shipping".  

**Rejection Rule:**  
- "Free shipping" is excluded if the order meets **a ∧ b** or **c ∧ d**, regardless of **e ∧ f**.

## OD08-004



**Revised Skill:**  
The promotion is determined by evaluating conditions in this priority order:  
1. **If the customer is a member (b) and placed the order on a weekend (f)** → "Double points" applies.  
2. **If the order includes a store-brand item (e)** → "Free shipping" applies.  
3. **If the order subtotal is at least CNY 200 (d) and placed via the app (c)** → "CNY 20 off" applies.  
4. **Otherwise**, "No promotion" is applied.  

**Target Label:**  
The correct label depends on the prioritized conditions above.  

**Predicted Correctness:**  
- **"Double points"** is correct if **b and f** are true (e.g., a member placing an order on a weekend).  
- **"Free shipping"** is correct if **e** is true and **b and f** are false.  
- **"CNY 20 off"** is correct if **d and c** are true and **e, b, f** are false.  
- **"No promotion"** is correct if none of the above conditions apply.  

**Key Uncertainties:**  
- The original rule’s prioritization of **e** over **b/f** was incorrect, as counterexamples show **b/f** takes precedence.  
- Cases where **e** and **b/f** are both true (e.g., a member placing a store-brand item on a weekend) now correctly apply **"Double points"** instead of **"Free shipping"**.  
- The **in_bucket** example aligns with the revised rule, as **e** is true and **b/f** are false, leading to **"Free shipping"** (submitted **"No promotion"** is incorrect).  

**Conclusion:**  
The revised rule resolves contradictions by prioritizing **b/f** over **e**, ensuring **"Double points"** applies when a member places an order on a weekend, even if a store-brand item is included. This aligns with counterexamples where **b/f** overrides **e**.

## OD08-005



**Inferred Skill:**  
The promotion "CNY 20 off" is applied if the order was placed through the app (fact **c**). If none of the other conditions (e.g., store-brand item, subtotal ≥ CNY 200, weekend order) are met, the default promotion is also "CNY 20 off."  

**Testable Condition:**  
If the order was placed via the app (**c** is true), the submitted label "CNY 20 off" is correct. If **c** is false and no other conditions apply, the default "CNY 20 off" is still correct.  

**Rejection:**  
This rule excludes the labels "Double points," "Free shipping," and "No promotion" in cases where **c** is true or the default applies.

## OD08-006



The promotion "Free shipping" is applied when the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact **d**). This is the consistent condition across all observed cases where "Free shipping" was correctly applied, regardless of other variables like membership status, order channel, or inclusion of store-brand items. 

**Testable condition**:  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (**d**), then the promotion "Free shipping" is applied. This rule holds for all provided observations where "Free shipping" was confirmed as correct. Counterexamples (e.g., orders with subtotal < CNY 200) would reject this rule.

## OD08-007



**Revised Skill:**  
The promotion is "No promotion" when the merchandise subtotal before discounts and excluding shipping is less than CNY 200 (¬d), **unless** other conditions override this. However, observed counterexamples show that even with ¬d, labels like "CNY 20 off" or "Free shipping" can apply if other factors (e.g., membership status, order channel, or store-brand items) are met. This suggests the original rule is incomplete, as the six facts (a, b, c, d, e, f) are not fully captured by ¬d alone.  

**Target Label:** "No promotion"  
**Condition on Public Facts:** When ¬d (subtotal < CNY 200), the default is "No promotion," but this is **not universally true** due to counterexamples where other conditions (e.g., b, c, e) led to different promotions.  
**Predicted Correctness:** The original rule is **partially correct** for cases where ¬d holds and no overriding conditions are present, but it **fails to account for exceptions** in the cross_feedback data.  

**Uncertainties:**  
- The exact combination of conditions that override the ¬d → "No promotion" default remains unclear.  
- Some counterexamples (e.g., ¬b, c, e with ¬d) suggest alternative rules, but without consistent patterns, the revised skill cannot definitively replace the original condition.
