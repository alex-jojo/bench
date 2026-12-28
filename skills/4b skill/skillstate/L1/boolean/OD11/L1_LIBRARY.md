# L1 Skill Library

## OD11-001



The promotion applied is determined by the first true condition among three specific combinations of facts. The correct rule is: **"CNY 20 off" is applied when the order includes a store-brand item (e) and is placed on Saturday or Sunday (f), provided neither of the earlier conditions (first order and membership, or app and subtotal ≥200) are met.** 

**Testable Condition:**  
If the order includes a store-brand item (e) and is placed on Saturday or Sunday (f), and the customer is not a first-order customer (¬a) and not a member (¬b), then the promotion is **"CNY 20 off"**. Otherwise, the promotion is determined by earlier conditions or defaults to "No promotion". 

This aligns with the feedback that the submitted "CNY 20 off" was incorrect in cases where earlier conditions (e.g., first order and membership) were true, confirming the priority of checking conditions in order.

## OD11-002



The correct promotion is determined by evaluating the following conditions in order:  
1. **If the order is placed on Saturday or Sunday (f is true)**: Apply **"Free shipping"**.  
2. **If the merchandise subtotal is at least CNY 200 (d is true)**: Apply **"CNY 20 off"**.  
3. **If the customer is a first-time member (a is true) and placed the order through the app (c is true)**: Apply **"Double points"**.  
4. **Otherwise**, apply **"No promotion"**.  

This logic aligns with the observations:  
- The second order (subtotal ≥200, Saturday) would trigger "CNY 20 off" (condition 2).  
- The third order (subtotal ≥200, not Saturday) would trigger "CNY 20 off" (condition 2).  
- The first order (not Saturday, subtotal <200) would default to "No promotion".  

The conditions prioritize "Free shipping" for weekend orders, "CNY 20 off" for high subtotals, and "Double points" for first-time members via app, with "No promotion" as the fallback.

## OD11-003



The correct promotion is **"Double points"** when the customer is a first-time order (a) and a member (b). 

**Skill:**  
If the customer has no prior orders (a is true) and is a member (b is true), the store applies **"Double points"** as the promotion. This is determined by the condition that checks for both a and b being true, which triggers the "Double points" offer. Other conditions (e.g., app usage, subtotal, or day of week) do not apply in the given examples, leading to the default "No promotion" if none of the three conditions are met. The feedback confirms that "Free shipping" is incorrect in these cases, aligning with the rule that "Double points" is the valid promotion when a and b are true.

## OD11-004



The reusable skill is: **If the customer is a first order (a is true), the promotion is "Double points". If the customer is a member (b is true) and the order includes a store-brand item (e is true), the promotion is "CNY 20 off". If the order was placed on Saturday or Sunday (f is true), the promotion is "Free shipping". Otherwise, the default is "No promotion".**  

This rule is testable by checking the first true condition among a, (b ∧ e), or f. For example:  
- A first-order customer (a true) triggers "Double points".  
- A member with a store-brand item (b ∧ e true) triggers "CNY 20 off".  
- A Saturday/Sunday order (f true) triggers "Free shipping".  
- If none of these apply, the default "No promotion" is used.  

This logic aligns with the observed cases where "No promotion" was incorrect, indicating the first true condition must override the default.

## OD11-005



The promotion "CNY 20 off" is applied when the merchandise subtotal is at least CNY 200 (d) and the order is placed on Saturday or Sunday (f), or includes a store-brand item (e). However, the conditions are evaluated in order, with the first true condition determining the label. The key insight is that the promotion applies when the subtotal meets the threshold (d), as both orders in the example have a subtotal of 218 CNY (d is true), and the promotion is correctly labeled in both cases. This suggests the promotion is tied to the subtotal threshold, regardless of other factors. 

**Testable Condition:**  
If the merchandise subtotal is at least CNY 200 (d), then the promotion is "CNY 20 off". This applies when the first three conditions (a, b, c) are false, and the subtotal meets the threshold, overriding other potential conditions.

## OD11-006



The promotion applied by the store is **"No promotion"**. This conclusion is based on the analysis of the provided order data, where none of the three conditions (a, b, c, d, e, f) were met in any of the cases. The three conditions, which must collectively use all six facts exactly once, were not triggered in any of the orders, leading to the default "No promotion" label. The key insight is that the store's policy does not apply any of the specified promotions (Double points, CNY 20 off, Free shipping) under the given conditions, as all orders fall outside the criteria for these promotions. The conditions likely involve combinations of membership status, order channel, subtotal, and day of the week, but none of the orders met the criteria for any of the promotions. Thus, the default "No promotion" is applied universally. 

**Skill:**  
If an order meets **none** of the three conditions (a, b, c, d, e, f) that define specific promotions, the store applies **"No promotion"** as the default. The three conditions collectively use all six facts (a–f) exactly once, but in the provided data, none of the orders satisfy any of them, leading to the default outcome.
