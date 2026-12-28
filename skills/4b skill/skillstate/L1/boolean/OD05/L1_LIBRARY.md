# L1 Skill Library

## OD05-001



The promotion applied by the store is **"No promotion"** when none of the following conditions are met:  
- **Condition 1**: The customer is a member (b) and placed via the app (c).  
- **Condition 2**: The order is on Saturday (f) and the subtotal is at least CNY 200 (d).  
- **Condition 3**: The order includes a store-brand item (e) and the subtotal is at least CNY 200 (d).  

**Rationale**: In both examples, the submitted label "CNY 20 off" was incorrect, and the conditions for "Double points" or "Free shipping" were not met (e.g., store-brand items were absent, and the order day for the second example was Wednesday). Since none of the three conditions apply, the default "No promotion" is the correct outcome. This skill rejects "CNY 20 off" when the order lacks store-brand items or is not placed on a weekend, and confirms "No promotion" when no other rules are triggered.

## OD05-002



The promotion applied by the store is **"No promotion"**. 

**Skill:**  
If none of the conditions (a, b, c, d, e, f) are met, the default promotion is "No promotion". However, based on the observations, the correct label for all four cases is **false** for "Double points", indicating that the actual promotion is not "Double points". The other options ("CNY 20 off", "Free shipping") do not align with the data, as the correct label for the third order (which meets conditions d and e) is also false. Thus, the only consistent outcome is "No promotion" when none of the conditions apply. 

**Testable Condition:**  
If the order does **not** meet any of the three conditions (a, b, c, d, e, f) and the default is "No promotion", then the promotion is "No promotion".

## OD05-003



The promotion applied in this case is **"CNY 20 off"**. The key condition is that if the merchandise subtotal meets or exceeds CNY 200 (fact **d**) or the order is placed through the app (fact **c**), the promotion is "CNY 20 off". In this example, the order satisfies **d** (subtotal = 218 CNY), so the promotion is "CNY 20 off", not "Free shipping". The submitted label "Free shipping" was incorrect because the order did not meet the criteria for that promotion (fact **e** and **f** are not both true). 

**Skill:** If the merchandise subtotal is at least CNY 200 (d) or the order is placed via the app (c), the promotion is **"CNY 20 off"**. This rule applies when the order meets either condition, overriding other potential promotions.

## OD05-004



The skill is determined by evaluating the order's attributes in sequence:  
**If the order is a first order (a), apply "Double points".**  
**If the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off".**  
**If the order is placed on Saturday or Sunday (f), apply "Free shipping".**  
**Otherwise, apply "No promotion".**  

This logic aligns with the observed cases:  
- The first order (a = true) triggers "Double points".  
- The second order (a = true) also triggers "Double points", despite a subtotal of 218 (d = true), as the first condition takes precedence.  
- The third order (f = true) triggers "Free shipping".  

The rejection of "No promotion" in all cases confirms that the promotion is determined by the first applicable condition, not the default.

## OD05-005



The promotion applied is **"CNY 20 off"** when the order meets the condition of having a **merchandise subtotal of at least CNY 200 (d)** and **including a store-brand item (e)**. This is the first true condition evaluated for all three orders, as the subtotal and store-brand item are both satisfied in every case. 

**Skill:**  
If the merchandise subtotal before discounts and shipping is at least CNY 200 **and** the order includes a store-brand item, apply **"CNY 20 off"**. This condition is prioritized over other potential promotions (e.g., membership discounts or weekend offers) because it is the first valid condition met in all three cases.

## OD05-006



The skill is that **Double points** are applied when any of the following conditions are true: the customer is a first-time order (a), is a member (b), or placed the order through the app (c). If none of these conditions are met, the default is **No promotion**. 

**Testable Condition:**  
If **a (first order)** is true, or **b (Member)** is true, or **c (order through app)** is true, then the promotion is **Double points**. Otherwise, the promotion is **No promotion**.  

This aligns with all four cases in the input, where the correct label is **Double points** for all instances, as each meets at least one of the conditions (a, b, or c). The other promotions (CNY 20 off, Free shipping) are not triggered in these cases.

## OD05-007



The promotion applied is **"Free shipping"** when the order meets the conditions of a merchandise subtotal of at least CNY 200 (d) and was placed on a Saturday or Sunday (f). This combination of facts (d and f) triggers the promotion, as confirmed by the example where both conditions are satisfied. 

**Skill:** If the merchandise subtotal is at least CNY 200 **and** the order was placed on a Saturday or Sunday, the store applies **"Free shipping"**. This condition is checked first, and if true, it overrides other potential promotions. 

**Testable Condition:**  
If (d: merchandise subtotal ≥ CNY 200) **and** (f: order day is Saturday/Sunday), then the promotion is **"Free shipping"**.

## OD05-008



The promotion is **"No promotion"** when none of the three conditions (a and d, b and e, c and f) are met. 

**Skill:**  
If the order is not a first order (a is false), not a member (b is false), not placed through the app (c is false), and the merchandise subtotal is less than CNY 200 (d is false), does not include a store-brand item (e is false), and the order day is not Saturday or Sunday (f is false), then the promotion is **"No promotion"**.  

This rule applies when all three conditions (a & d, b & e, c & f) are false, leading to the default outcome. The example confirms this: both orders failed all three conditions, resulting in "No promotion".
