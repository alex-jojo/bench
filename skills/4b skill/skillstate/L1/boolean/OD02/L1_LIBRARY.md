# L1 Skill Library

## OD02-001



The promotion applied is **Free shipping** for orders placed through the app on Saturday or Sunday. The three conditions are evaluated in order:  
1. **If the order is placed through the app (c) and the order is on Saturday or Sunday (f)**, apply **Free shipping**.  
2. **If the order is a first order (a)**, apply **Double points**.  
3. **If the order includes a store-brand item (e)**, apply **CNY 20 off**.  

The default is **No promotion**. This aligns with the data: in the third order (app + Saturday), the correct promotion is **Free shipping**, while submitted **CNY 20 off** is false. The conditions prioritize app + Saturday/Sunday over other criteria, ensuring consistency with the observed outcomes.

## OD02-002



The skill is to evaluate the order against three conditions in sequence. If any condition is met, the corresponding promotion applies; otherwise, the default "No promotion" is used. The conditions are structured as follows:

1. **First Condition**: If the customer is a first-order customer (**a**) and a member (**b**), apply **"Double points"**.  
2. **Second Condition**: If the order is placed via the app (**c**) and the merchandise subtotal is at least CNY 200 (**d**), apply **"CNY 20 off"**.  
3. **Third Condition**: If the order includes a store-brand item (**e**) and was placed on a weekend (**f**), apply **"Free shipping"**.  

If none of these conditions are met, the default **"No promotion"** applies.  

In the example, the order fails all three conditions (a is true but b is false, c is false, d is false, e is true but f is false), so the default "No promotion" is correct. The submitted label "Double points" is invalid because the first condition is not met.

## OD02-003



The promotion is determined by the first true condition among the following:  
1. **a (first order) AND b (member)** → "Double points"  
2. **d (subtotal ≥ CNY 200)** → "CNY 20 off"  
3. **e (store-brand item)** → "Free shipping"  
Default: "No promotion"  

**Rationale**:  
- The first order meets **a** (first order) and **b** (member), triggering "Double points" (correct promotion).  
- The second order meets **a** (first order) but **b** is false, so the first condition fails. It then meets **d** (subtotal ≥ 200), triggering "CNY 20 off" (correct promotion).  
- The submitted label "Free shipping" was incorrect for both orders, indicating the promotion is not based on **e** (store-brand item) in these cases.  

**Key Rule**: The promotion is applied based on the first true condition in the order of **a & b → d → e**, with "No promotion" as the fallback. This aligns with the observed outcomes where "Free shipping" was invalid.

## OD02-004



The promotion applied depends on the first true condition among the following:  
**If the order was placed through the app (c), apply "Free shipping".**  
**If the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off".**  
**If the order includes a store-brand item (e), apply "Double points".**  
**Otherwise, apply "No promotion".**  

This rule is validated by the example orders:  
- The second order (app → c) correctly triggers "Free shipping".  
- The first order (subtotal ≥200 → d) triggers "CNY 20 off".  
- The third order (store-brand item → e) triggers "Double points".  
All three cases reject "No promotion" as the correct label, confirming the rule's validity.  

**Testable condition:**  
If the order was placed through the app (c), the promotion is "Free shipping". Otherwise, if the subtotal is ≥200 (d), the promotion is "CNY 20 off". Otherwise, if the order includes a store-brand item (e), the promotion is "Double points". Otherwise, the promotion is "No promotion".

## OD02-005



The promotion "CNY 20 off" applies when a customer is a first-time orderer (a), a member (b), and the merchandise subtotal is at least CNY 200 (d). This condition is prioritized over other factors like order day (f) or store-brand items (e). The first-order and membership status, combined with the subtotal threshold, trigger the promotion. 

**Skill:**  
If the customer is a first-order (a), a member (b), and the merchandise subtotal is at least CNY 200 (d), then apply "CNY 20 off". This condition is checked first, overriding other potential triggers like Saturday/Sunday orders (f) or store-brand items (e).

## OD02-006



The promotion is determined by evaluating three conditions in order:  
1. **If the customer is a first order (a) and a member (b)**, apply **"Double points"**.  
2. **If the order is placed through the app (c) and the subtotal is at least CNY 200 (d)**, apply **"CNY 20 off"**.  
3. **If the order includes a store-brand item (e) or was placed on Saturday (f)**, apply **"Free shipping"**.  
If none of these conditions are met, the default is **"No promotion"**.  

This logic aligns with the observed outcomes:  
- First-order members (a and b) receive "Double points".  
- App orders with a subtotal ≥ CNY 200 (c and d) get "CNY 20 off".  
- Store-brand items or Saturday orders (e or f) trigger "Free shipping".  
- All other cases default to "No promotion".  

The conditions are structured to prioritize the first applicable rule, ensuring consistent promotion application based on the six distinct facts (a–f).

## OD02-007



The promotion applied is **"Free shipping"** when the order is placed on **Saturday or Sunday** (fact f). This is determined by checking the order day first. If the order is placed on a weekend (f is true), the label is "Free shipping", overriding other conditions. 

**Skill:**  
If the order day is Saturday or Sunday (f is true), apply "Free shipping". This condition is checked first and overrides other potential promotions. 

**Rationale:**  
Both orders in the dataset have the order day as Saturday (f is true), and the correct label is "Free shipping". Despite the presence of other facts (e.g., a, b, c, d), the order day being a weekend is the first true condition, leading to the "Free shipping" promotion. This aligns with the problem's requirement that the first true condition determines the label, even if other facts are not directly involved in the promotion logic.

## OD02-008



The skill is: **If none of the three conditions (a, b, c, d, e, f) are met, the promotion is "No promotion".**  

**Testable Condition:**  
If the order is a first order (a) **and** the subtotal is at least CNY 200 (d) **and** the order includes a store-brand item (e), then apply "Double points". If the customer is a member (b) **and** the subtotal is at least CNY 200 (d), apply "CNY 20 off". If the order is placed through the app (c) **and** on Saturday/Sunday (f), apply "Free shipping". Otherwise, apply "No promotion".  

**Rationale:**  
The example shows that even though the order is a first order (a is true), the promotion defaults to "No promotion". This implies that the three conditions (likely combinations of a, d, e and b, d, e and c, f) were not met, leading to the default. The skill ensures that promotions are applied only when specific fact combinations are satisfied; otherwise, "No promotion" is the default.
