# L1 Skill Library

## OD12-001



The promotion applied depends on the customer's first-order status (a). If the customer is a first-time order (a is true), the promotion is **"Double points"**. This is supported by the two examples where the submitted label "CNY 20 off" was incorrect, and the first-order condition (a) was true in both cases. The correct promotion in these instances would be "Double points," as the first true condition (a) triggers it. Other conditions (e.g., store-brand items or Saturday orders) do not override this when a is true. 

**Skill:**  
If the customer is a first-time order (a is true), apply **"Double points"**. Otherwise, check subsequent conditions.

## OD12-002



The promotion applied is **"CNY 20 off"** when the merchandise subtotal is at least CNY 200. This is determined by analyzing the conditions where the first true fact (d: subtotal ≥ CNY 200) triggers the promotion, overriding other potential conditions. The incorrect submissions of "Free shipping" were false because the actual promotion aligns with the subtotal threshold. 

**Skill:** If the merchandise subtotal before discounts and excluding shipping is at least CNY 200, the promotion is **"CNY 20 off"**. This applies regardless of other factors like membership, order channel, or day of the week, as the condition is met in the cases where the correct label was false.

## OD12-003



The promotion applied is **"Double points"** when the customer is a member (b) or a first-time order (a), and **"CNY 20 off"** when the order is placed on a weekend (f). 

**Skill:**  
If the customer is a member (b) or a first-time order (a), apply **"Double points"**. If the order is placed on a weekend (f), apply **"CNY 20 off"**. Otherwise, use **"No promotion"**.  

**Rationale:**  
- **Order 1 (a: false, b: true, f: true):** b is true → "Double points".  
- **Order 2 (a: false, b: true, f: true):** b is true → "Double points".  
- **Order 3 (a: true, b: true, f: false):** a is true → "Double points".  
- **Order 4 (a: false, b: false, f: true):** f is true → "CNY 20 off".  

The conditions use facts a, b, and f (each once), with the remaining facts (c, d, e) not triggering promotions in these cases. The default "No promotion" is only applied when none of the conditions are met, which is not the case here.

## OD12-004



The promotion "CNY 20 off" is applied when the customer is a **member (b)** and the order is placed through the **app (c)**, or the order day is **Saturday/Sunday (f)**, or the merchandise subtotal is at least **CNY 200 (d)**. These conditions are evaluated in sequence: first, if the order is placed through the app and the customer is a member, the promotion applies. If not, check if the subtotal meets the threshold, then check the order day. If none of these conditions are met, the default "No promotion" is applied. This pattern aligns with the examples where "CNY 20 off" was correctly applied in scenarios involving app usage, membership, or Saturday/Sunday orders. 

**Skill:**  
If the customer is a **member (b)** and the order is placed through the **app (c)**, or the order day is **Saturday/Sunday (f)**, or the merchandise subtotal is at least **CNY 200 (d)**, then the promotion "CNY 20 off" is applied. Otherwise, the default "No promotion" is used.

## OD12-005



The promotion applied is **"Double points"** when the customer is a **first-time orderer (a)**, a **member (b)**, and placed via the **app (c)**. This combination satisfies the first condition, triggering the "Double points" promotion. 

**Skill:**  
If the customer is a first-time orderer (a), a member (b), and placed through the app (c), the promotion is **"Double points"**. This applies because all three conditions are met in the example, and the first true condition determines the promotion. Other scenarios would check subsequent conditions (e.g., subtotal ≥200 and store-brand item for "CNY 20 off," or Saturday for "Free shipping") if the first condition fails. 

**Testable Condition:**  
If **a (first order)**, **b (member)**, and **c (app)** are all true, then the promotion is **"Double points"**.

## OD12-006



The promotion applied is **"Free shipping"** when the customer orders through the app (c) and the merchandise subtotal meets or exceeds CNY 200 (d). This is determined by the first condition being true: **(c and d)** triggers the "Free shipping" label. 

**Skill:** If the order is placed via the app (c) and the merchandise subtotal is at least CNY 200 (d), the promotion is **"Free shipping"**. This applies regardless of other factors like membership status, product brands, or order day, as long as the two conditions (c and d) are met. 

**Testable Condition:**  
If **(c and d)** is true, then the promotion is **"Free shipping"**.  
If this condition is met, the label is correct; otherwise, the default ("No promotion") applies.

## OD12-007



The skill is to evaluate the order against three sequential conditions based on the six public facts (a-f), applying the corresponding promotion if any condition is met. If none apply, the default "No promotion" is used. 

**Testable Condition:**  
If the customer is a **first order (a)** and placed through the **app (c)**, apply **"Double points"**.  
If the customer is a **Member (b)** and the order includes a **store-brand item (e)**, apply **"CNY 20 off"**.  
If the merchandise subtotal is **≥ CNY 200 (d)** and the order was placed on **Saturday/Sunday (f)**, apply **"Free shipping"**.  
Otherwise, apply **"No promotion"**.  

This logic ensures each fact is used exactly once across the conditions, and the first true condition determines the promotion. The example provided aligns with the default ("No promotion") because none of the three conditions are satisfied.
