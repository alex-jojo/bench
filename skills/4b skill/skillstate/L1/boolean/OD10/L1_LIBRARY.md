# L1 Skill Library

## OD10-001



The store applies promotions based on the following conditions, evaluated in sequence:  
1. **If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d)**, apply **"Double points"**.  
2. **If the order was placed on Saturday or Sunday (f)**, apply **"Free shipping"**.  
3. **If the customer is a member (b), placed the order through the app (c), and is a first-order customer (a)**, apply **"CNY 20 off"**.  
4. **Otherwise**, apply **"No promotion"**.  

This logic aligns with the observations:  
- In the first order (subtotal < 200, not Saturday), none of the conditions apply, so **"No promotion"** is correct.  
- In the second order (subtotal ≥ 200, store-brand item), the first condition triggers **"Double points"**, not "CNY 20 off".  

The skill rejects "CNY 20 off" when the subtotal is below 200 or the order is not on weekends, and prioritizes "Double points" for qualifying store-brand orders.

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



The promotion applied is **"No promotion"** when none of the three conditions (a, d, or e) are met. 

**Skill:**  
If none of the following conditions are true:  
- The customer is a first-order customer (a),  
- The merchandise subtotal is at least CNY 200 (d),  
- The order includes a store-brand item (e),  

then the promotion is **"No promotion"**.  

This is confirmed by all examples where the correct label is "No promotion," indicating that the three conditions (a, d, e) are never satisfied in the provided data. The default applies when none of the three conditions hold, resulting in no discount or special offer.
