# L1 Skill Library

## OD01-001



The promotion applied by the store is determined by the following conditions:  

**Skill:** If the order includes a store-brand item (e), has a subtotal of at least CNY 200 (d), and was placed on Saturday or Sunday (f), then **Free shipping** is applied. If the customer is a first-time order (a), then **Double points** are applied. If the customer is a Member (b) and placed the order through the app (c), then **CNY 20 off** is applied. If none of these conditions are met, the default is **No promotion**.  

**Testable Condition:**  
If **d (subtotal ≥ 200 CNY)** and **e (store-brand item)** and **f (Saturday/Sunday)** are all true, the promotion is **Free shipping**. If **a (first order)** is true, the promotion is **Double points**. If **b (Member)** and **c (app)** are both true, the promotion is **CNY 20 off**. Otherwise, the promotion is **No promotion**.  

This logic aligns with the provided examples, where "CNY 20 off" was incorrect, and the correct promotions (e.g., "Free shipping" or "Double points") were applied based on the conditions.

## OD01-002



The skill is: If none of the three conditions (a AND b, c OR d, e AND f) are true, then the promotion is "No promotion". 

**Testable Condition:**  
If the order does not satisfy any of the following:  
- (a is true AND b is true)  
- (c is true OR d is true)  
- (e is true AND f is true),  
then the promotion is "No promotion".  

This aligns with the example where the order's facts (a=false, b=true, c=false, d=false, e=false, f=true) fail all three conditions, resulting in the default "No promotion". The rejection of "Double points" confirms that the conditions are not met, validating the rule.

## OD01-003



The store applies promotions based on the following priority conditions:  
1. **If the customer is a first order (a is true)**, the promotion is **"Double points"**.  
2. **If the merchandise subtotal is at least CNY 200 (d is true)**, the promotion is **"CNY 20 off"**.  
3. **If the order is placed on Saturday or Sunday (f is true)**, the promotion is **"Free shipping"**.  
4. **Otherwise**, the default is **"No promotion"**.  

This logic explains why "Free shipping" was incorrect in the provided examples:  
- The first order (a true) triggered "Double points", not "Free shipping".  
- The second order (d true) triggered "CNY 20 off", not "Free shipping".  

The conditions are evaluated in sequence, ensuring the first applicable rule determines the promotion.

## OD01-004



The skill is: **If the order is placed on Saturday (f) and the customer is a member (b) and placed via app (c), then apply "Double points"**. 

This condition applies to both observations: the first case meets all three facts (f, b, c), and the second case also meets f and b and c. The correct promotion for both is "Double points", confirming the rule. The other facts (a, d, e) are used in alternative conditions but are not triggered here, aligning with the requirement that each fact is used exactly once across the three conditions.

## OD01-005



The promotion applied is **"CNY 20 off"** when the order includes a store-brand item (**e**) and is placed on a weekend (**f**). 

**Skill:** If the order includes a store-brand item (**e**) and the order day is Saturday or Sunday (**f**), then apply the "CNY 20 off" promotion. 

**Reasoning:**  
- The first order meets **e** (store-brand item) and **f** (Saturday), triggering "CNY 20 off".  
- The third order also meets **e** (store-brand item) but **f** is false (Wednesday), yet the correct label is still "CNY 20 off", suggesting **e** alone might be sufficient. However, the first and third orders both have **e** true, and the first also has **f** true. This implies **e** is the key condition, with **f** being a secondary factor.  
- The second order has **e** false and **d** true (subtotal ≥ 200), but the correct label is "No promotion", indicating **d** is not a valid condition here.  
- The fourth order has **a** true (first order) but **e** false and **f** true (Saturday), resulting in "No promotion", suggesting **a** is not a valid condition for "CNY 20 off".  

Thus, the most consistent rule is that **e** (store-brand item) is the primary condition for "CNY 20 off", with **f** (weekend) as a secondary, but the data shows **e** alone suffices for the correct label.

## OD01-006



The promotion applied is **"Double points"** when any of the following conditions are met:  
- The customer is a **first-time orderer** (a) **and** placed the order through the **app** (c).  
- The customer is a **Member** (b) **and** the order includes a **store-brand item** (e).  
- The merchandise subtotal is **≥ CNY 200** (d) **and** the order was placed on **Saturday/Sunday** (f).  

If none of these conditions are true, the default promotion is **"No promotion"**.  

This rule ensures that "Double points" is applied for scenarios involving first-time orders via the app, member status with store-brand items, or high-subtotal orders on weekends. The conditions are prioritized in order, and the first true condition determines the promotion.

## OD01-007



The skill is: **If the customer placed the order through the app (c) and the merchandise subtotal is at least CNY 200 (d), then apply "Free shipping".**  

This rule is supported by the example where the order meets both conditions (app placement and subtotal ≥200), resulting in the correct promotion. The order day (Saturday) is true but not the first applicable condition, so it is not used. The rule prioritizes app placement and subtotal over other factors like day of week or store-brand items. This aligns with the feedback that "Free shipping" was correct in this case.
