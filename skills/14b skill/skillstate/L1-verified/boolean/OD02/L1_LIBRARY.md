# L1 Skill Library

## OD02-001



The promotion "CNY 20 off" is applied **only when** the customer is a **Member** (fact b) **and** the order includes a **store-brand item** (fact e). If either of these conditions is unmet, the promotion does not apply. 

**Testable condition**:  
If the customer is a Member **AND** the order includes a store-brand item, then "CNY 20 off" is valid. Otherwise, it is not.  

**Rejection**:  
The submission "CNY 20 off" is incorrect when either the customer is not a Member (e.g., "Regular customer") or the order lacks a store-brand item, even if other conditions (e.g., first order, app usage, subtotal ≥200) are met.

## OD02-002



**Revised Skill:**  
"Double points" applies when the customer is a **Member** (b) **or** the order was placed via the **app** (c). If either is true, "Double points" is correct. Otherwise, it is incorrect.  

**Target Label:** "Double points"  
**Condition on Public Facts:**  
- If **b (Membership status is "Member")** is true **OR** **c (order placed via app)** is true → "Double points" is correct.  
- If both **b** and **c** are false → "Double points" is incorrect.  

**Predicted Correctness:**  
- The revised condition aligns with the counterexamples where "Double points" was correctly applied even when only one of b or c was true (e.g., Member via Website, Regular customer via App).  
- The in_bucket example (both b and c false) correctly rejects "Double points" and defaults to "No promotion."  

**Uncertainties:**  
- The other promotion conditions (e.g., "CNY 20 off," "Free shipping") are not fully defined in the feedback, so their rules remain unclear.  
- The original task’s three conditions and default are not explicitly provided, so the revised rule focuses solely on "Double points" based on available evidence.

## OD02-003



**Testable Condition:**  
If the order is the customer's first order (a) **and** the merchandise subtotal is at least CNY 200 (d), then "Double points" applies. Otherwise, check if the order includes a store-brand item (e) **or** was placed on a weekend (f), which triggers "CNY 20 off". If neither, check if the customer is a member (b) **and** placed the order via app (c), which triggers "Free shipping". If none, default to "No promotion".  

**Rejection:**  
The submission of "Free shipping" is incorrect when the first condition (a AND d) is true, as "Double points" would take precedence over "Free shipping" in the evaluation order.

## OD02-004



**Skill:**  
If the customer placed the order through the app **and** it is their first order, apply **Double points**. If the merchandise subtotal is at least CNY 200, apply **CNY 20 off**. If the order includes a store-brand item, apply **Free shipping**. Otherwise, apply **No promotion**.  

**Testable Condition:**  
- **Submitted label:** "No promotion" is **incorrect** if **any of the following are true**:  
  1. The order is the customer's first (a) **and** placed via the app (c).  
  2. The merchandise subtotal is ≥ CNY 200 (d).  
  3. The order includes a store-brand item (e).  

**Rejection Logic:**  
- If the submitted label is "No promotion" but any of the three conditions above are met, the label is **excluded**.  

**Counterexamples:**  
- A non-member (b is false) placing an order via the app (c) with a subtotal of CNY 200 (d) would still qualify for "CNY 20 off" (condition 2).  
- A regular customer (b is false) with a store-brand item (e) would trigger "Free shipping" regardless of order channel or subtotal.

## OD02-005



**Reusable Skill:**  
If the customer is a first-time order (a), is a member (b), and the merchandise subtotal is at least CNY 200 (d), then apply "CNY 20 off".  

**Testable Condition:**  
When **a**, **b**, and **d** are all true, the label **"CNY 20 off"** is correct. This rule is supported by the two examples, where despite variations in **e** (store-brand item presence) and **f** (weekend order), the promotion was consistently applied when **a**, **b**, and **d** held. Counterexamples would require cases where **a**, **b**, and **d** are true but the promotion differs.

## OD02-006



**Skill:**  
"Double points" is applied if **(a) the customer is a member (b) and placed the order via the app (c)**, **or (b) the order includes a store-brand item (e) and the subtotal is ≥ CNY 200 (d)**, **or (c) the customer is a first-time order (a) with a subtotal ≥ CNY 200 (d)**, **or (d) the customer is a member (b) and the order was placed on a weekend (f)**.  

**Testable Condition:**  
If **(b ∧ c)** or **(e ∧ d)** or **(a ∧ d)** or **(b ∧ f)** is true, then **"Double points"** is the correct promotion. Rejection applies only if none of these conditions hold.  

**Counterexamples:**  
- If a customer is a **member (b)** but placed the order on a **weekday (¬f)** and **not via the app (¬c)**, and no other conditions apply, "Double points" might not be triggered.  
- If the order includes a store-brand item (e) and meets the subtotal (d), but the customer is **not a member (¬b)** and **not a first-time order (¬a)**, the promotion should still apply via the (e ∧ d) rule.

## OD02-007



**Revised Skill:**  
If the order was placed through the app **and** on a weekend (Saturday or Sunday), the promotion is **"Free shipping"**. This condition uses facts **c** (order via app) and **f** (weekend order day).  

**Target Label:** "Free shipping"  
**Condition:** When **c** (app) is true **and** **f** (weekend) is true.  
**Predicted Correctness:** True for the in_bucket records, as both examples meet **c** and **f**.  

**Residual Uncertainty:**  
- The rule does not address other promotions (e.g., "CNY 20 off," "Double points") or their conditions.  
- Cross_feedback examples where **c** is false (website) or **f** is false (weekday) show other labels, but these are not covered by this rule.  
- The original problem states that each of the six facts (a–f) is used once across the three conditions, but this rule only uses **c** and **f**. Other conditions (e.g., **d** or **e**) may apply to other promotions, but they are not defined here.  

**Conclusion:** The rule aligns with the in_bucket examples and excludes cases where **c** or **f** is false. However, it does not fully resolve all possible promotions due to incomplete conditions.

## OD02-008



**Skill:**  
If the customer's first order (a) and merchandise subtotal is at least CNY 200 (d), apply **"Double points"**. If the customer is a member (b), placed the order via the app (c), and the order was on a weekend (f), apply **"CNY 20 off"**. If the order includes a store-brand item (e) and was **not** placed on a weekend (¬f), apply **"Free shipping"**. Otherwise, apply **"No promotion"**.  

**Testable Condition:**  
When the customer is a first-time buyer (a), has a subtotal of at least CNY 200 (d), and includes a store-brand item (e), **"Double points"** is applied. If the customer is a member (b), used the app (c), and ordered on a weekend (f), **"CNY 20 off"** is applied. If the order includes a store-brand item (e) and was **not** placed on a weekend (¬f), **"Free shipping"** is applied. If none of these conditions are met, **"No promotion"** is the default.  

**Rejection:**  
A submission of **"Free shipping"** would be incorrect if the order was placed on a weekend (f) and included a store-brand item (e), as the condition requires ¬f.
