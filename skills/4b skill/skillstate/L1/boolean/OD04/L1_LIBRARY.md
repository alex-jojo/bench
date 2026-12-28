# L1 Skill Library

## OD04-001



The promotion applied depends on the first true condition among three structured checks:  
1. **If the customer is a member (b) and the order is on Saturday (f)** → "Double points".  
2. **If the order is placed via the app (c) and includes a store-brand item (e)** → "Free shipping".  
3. **If the merchandise subtotal is at least CNY 200 (d)** → "CNY 20 off".  
Default: "No promotion".  

In the provided cases, the first true condition for both orders is **"Double points"** (for the first order) or **"Free shipping"** (for the second order), ruling out "CNY 20 off" as the correct label. This aligns with the feedback that the submitted "CNY 20 off" was incorrect. The skill emphasizes evaluating conditions in sequence, prioritizing membership and day-of-week factors over subtotal or app-specific criteria.

## OD04-002



The promotion applied in this instance is **"CNY 20 off"**. The key conditions that determine this are:  
- **e (order includes a store-brand item)** and **d (merchandise subtotal ≥ CNY 200)** are both true.  
- The customer is a **Member (b)**, but this fact is not directly tied to the promotion in this case.  
- The order was placed on **Saturday (f)**, but this does not override the store-brand and subtotal conditions.  

The correct promotion is triggered by the combination of **store-brand item** and **subtotal ≥ CNY 200**, which aligns with the "CNY 20 off" rule. The submitted label "Double points" is invalid here because the conditions for that promotion (e.g., app placement or membership alone) are not met.  

**Skill:** If an order includes a store-brand item and the merchandise subtotal is at least CNY 200, apply **"CNY 20 off"**. This overrides other potential promotions like "Double points" or "Free shipping" when the conditions for this rule are satisfied.

## OD04-003



The promotion is determined by evaluating three conditions in sequence. If any condition is met, the corresponding promotion applies; otherwise, the default is "No promotion." The conditions are:  
1. **First order (a)** and **subtotal ≥ CNY 200 (d)** → "Double points."  
2. **Membership is "Member" (b)** and **order includes a store-brand item (e)** → "CNY 20 off."  
3. **Order placed via app (c)** or **order on Saturday/Sunday (f)** → "Free shipping."  

If none of these conditions are true, the default is "No promotion." This logic ensures that promotions are applied based on specific combinations of facts, with the first matching condition taking precedence. For example, in the provided case, the order was a first order (a true) but the subtotal was below 200 (d false), membership was "Regular customer" (b false), no store-brand item (e false), and placed on Wednesday (f false), so none of the conditions applied, resulting in "No promotion."

## OD04-004



The promotion applied is **"Double points"** when the customer is a **Member**, placed the order through the **App**, and the order includes a **store-brand item**. This is determined by analyzing the conditions where these three facts (b, c, e) are true, which align with the first, third, and fifth orders. The other conditions (d, f, a) are not directly tied to the correct promotion in these cases, but the problem's structure requires using each fact exactly once across the three conditions. Thus, the rule is:  
**If the customer is a Member (b), ordered via App (c), and includes a store-brand item (e), then apply "Double points".**  

This matches the observed outcomes where the correct label is not "No promotion" in these scenarios.

## OD04-005



The skill is: **If the merchandise subtotal is at least CNY 200 and the order does not include a store-brand item, apply "CNY 20 off".**  

This condition is derived from the example where the order met `d` (subtotal ≥ 200) and `not e` (no store-brand items), leading to the correct promotion. The logic ensures that only orders with sufficient subtotal and excluding store-brand items trigger the "CNY 20 off" discount. Other conditions (e.g., first-order eligibility or weekend purchases) are handled by separate rules, but this specific combination of facts reliably maps to the label in the example.  

**Testable condition:**  
If `d` (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200) **and** `not e` (product_brands ≠ "store-brand"), then apply "CNY 20 off".  

This rule excludes cases where store-brand items are present, ensuring the promotion applies only to non-store-brand orders meeting the subtotal threshold.

## OD04-006



The promotion applied is **"Double points"** when any of the six public facts (a, b, c, d, e, f) is true, and **"No promotion"** otherwise. This is determined by evaluating the conditions in order: if **a** (first order) is true, or **b** (Membership is Member) is true, or **c** (order through app) is true, or **d** (subtotal ≥ CNY 200) is true, or **e** (store-brand item) is true, or **f** (order on Saturday/Sunday) is true, the promotion is "Double points". If none apply, the default is "No promotion". 

**Skill:**  
If any of the public facts **a, b, c, d, e, f** is true, the promotion is **"Double points"**. Otherwise, the promotion is **"No promotion"**.

## OD04-007



The promotion applied in this instance is **"Free shipping"** when the order is placed through the app (c) **and** includes a store-brand item (e), and the order is placed on Saturday or Sunday (f). This is determined by evaluating the conditions in order, where the second condition (c and e) is met, triggering the promotion. 

**Testable Condition:**  
If the order was placed through the app (c) **and** includes a store-brand item (e), then the promotion is **"Free shipping"**.  

This rule is supported by the example where the order met both conditions (c and e) and the correct promotion was "Free shipping." The conditions are evaluated in sequence, ensuring that the first applicable rule is applied.

## OD04-008



The skill is that if none of the three conditions (a, b, c, d, e, f) are met, the default promotion "No promotion" applies. Specifically, the conditions are evaluated in order, and if none are true, the default is used. The three conditions likely involve combinations of the facts that do not apply to any of the provided cases, leading to the default being selected. 

**Testable Condition:**  
If none of the conditions (a, b, c, d, e, f) are met, then the promotion is "No promotion".  

**Explanation:**  
In all three provided cases, the conditions (a, b, c, d, e, f) are not met in a way that triggers any of the three conditions, resulting in the default label "No promotion". This suggests that the three conditions are designed to apply to specific combinations of facts not present in these examples, while the default is used when none of the conditions are satisfied.
