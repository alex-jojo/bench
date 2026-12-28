# L1 Skill Library

## OD03-001



The promotion applied in this instance is **"Double points"** when the customer is a first order (a is true). 

**Skill:**  
If the customer's order is their first (a is true), apply the **"Double points"** promotion. Otherwise, check for a store-brand item (e) to apply **"CNY 20 off"**, or if the order is placed on Saturday (f), apply **"Free shipping"**. If none of these conditions are met, default to **"No promotion"**. 

This rule aligns with the example where the submitted label ("CNY 20 off") was incorrect, indicating that the correct promotion for a first-order customer is "Double points." The conditions are evaluated in sequence, ensuring the first applicable rule is used.

## OD03-002



The promotion applied is **"No promotion"**. The conditions for "Double points" are not met in either order. The first order includes a store-brand item (e), a first order (a), and was placed via the app (c), but the customer is a regular customer (b is false), and the order was placed on Saturday (f). The second order lacks the store-brand item (e) and the Saturday day (f). The three conditions likely prioritize membership status (b) or other factors not met in either case, leading to the default "No promotion". 

**Skill:** If the customer is a regular customer (b is false) and the order does not meet the criteria for other promotions (e.g., store-brand item, Saturday day, or subtotal thresholds), the default promotion is "No promotion".

## OD03-003



The skill is: **If the merchandise subtotal is at least CNY 200 (d) and the order was placed on Saturday (f), then apply "CNY 20 off"**.  

**Reasoning**:  
- Both orders in the example have a subtotal of 218 CNY (d true) and were placed on Saturday (f true).  
- The submitted label "Free shipping" was incorrect, implying the correct promotion is not "Free shipping".  
- The first order (a true) has no store-brand items (e false), while the second (a false) includes a store-brand item (e true).  
- The default "No promotion" is unlikely, as both orders meet d and f.  
- The only consistent pattern is that **d and f together** (subtotal ≥ 200 and Saturday) trigger a promotion. Since "Free shipping" was rejected, the remaining plausible label is "CNY 20 off" for this scenario.  

**Testable Condition**:  
If **d (merchandise subtotal ≥ CNY 200)** and **f (order day is Saturday)**, then apply **"CNY 20 off"**.

## OD03-004



The store applies promotions based on the first of three conditions evaluated in order, with the default being "No promotion". The three conditions are:  
1. **a OR b** (first order or membership status is "Member") → "Double points"  
2. **c OR d** (order through app or subtotal ≥ 200 CNY) → "CNY 20 off"  
3. **e OR f** (store-brand item or order on Saturday/Sunday) → "Free shipping"  

**Key Logic**:  
- If **a OR b** is true, apply "Double points".  
- Else, if **c OR d** is true, apply "CNY 20 off".  
- Else, if **e OR f** is true, apply "Free shipping".  
- Otherwise, use "No promotion".  

This structure ensures each of the six facts (a–f) is used exactly once across the conditions. For example, the first order (a true) triggers "Double points", while an order with a store-brand item and Saturday day (e OR f true) triggers "Free shipping". The default applies only when none of the conditions are met.

## OD03-005



The skill is that if a customer is a **Member** (b) and placed the order through the **App** (c), the promotion is **CNY 20 off**. This is determined by checking the conditions in order: first, if the order meets the criteria for the first condition (e.g., first order and weekend), then the second condition (member and app) is evaluated. If the second condition is true, the promotion applies. This rule is validated by the example where the customer is a member, used the app, and the promotion was correctly applied. 

**Testable Condition:**  
If the customer is a **Member** (b) and the order was placed through the **App** (c), then the promotion is **CNY 20 off**.

## OD03-006



The reusable skill is: **If the customer is a member (b) and placed the order through the app (c), then apply "Double points" as the promotion.**  

This is supported by the example where the customer is a member, used the app, and the promotion was "Double points," even though the order was placed on Saturday (f) and the subtotal was below CNY 200 (d). The first condition (b and c) is checked first, overriding other potential conditions like f or d. The store-brand item (e) is not part of the conditions here, as the promotion is determined solely by membership and app usage. This rule aligns with the example and avoids conflicts with other conditions.

## OD03-007



The promotion applied is **"Free shipping"** when the order is placed on **Saturday or Sunday (f)** or includes a **store-brand item (e)**. The conditions are evaluated in order, and the first true condition determines the promotion. 

**Skill:**  
If the order is placed on Saturday or Sunday (f) or includes a store-brand item (e), then the promotion is **"Free shipping"**. 

**Testable Condition:**  
If **f (order placed on Saturday/Sunday)** is true **or** **e (order includes a store-brand item)** is true, then the promotion is **"Free shipping"**. 

This condition aligns with the examples where "Free shipping" was correct, including cases where the order was placed on weekends (f) or included store-brand items (e), even when other factors like membership status (b) or subtotal (d) were not met. The default "No promotion" applies only when none of these conditions are true.

## OD03-008



The store applies **"No promotion"** when none of the following three conditions are met:  
1. **If the customer is a Member (b) and the order includes a store-brand item (e)**, then "Double points".  
2. **If the order is placed through the app (c) and the merchandise subtotal is at least CNY 200 (d)**, then "CNY 20 off".  
3. **If the order includes a store-brand item (e) and the order is placed on Saturday or Sunday (f)**, then "Free shipping".  

**Testable Condition:**  
If the customer is a Member (b) and the order includes a store-brand item (e), apply "Double points". Otherwise, if the order is placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off". Otherwise, if the order includes a store-brand item (e) and the order is placed on Saturday or Sunday (f), apply "Free shipping". Otherwise, apply **"No promotion"**.  

**Key Insight:**  
The correct promotion is "No promotion" when none of the three conditions (Member + store-brand item, app + subtotal, store-brand item + weekend) are satisfied. This aligns with both orders in the dataset, where all three conditions are false.
