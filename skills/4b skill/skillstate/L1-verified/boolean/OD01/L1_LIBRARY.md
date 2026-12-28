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



The correct promotion applied is **"CNY 20 off"** when the order includes a store-brand item (**e**). The conditions and default are evaluated as follows:

- **Condition 1 (e):** If the order includes a store-brand item (**e**), apply "CNY 20 off". This is supported by the in_bucket data where orders with **e** true (regardless of other factors) are correctly labeled as "CNY 20 off".  
- **Condition 2 (f):** If the order is placed on a weekend (**f**), apply "CNY 20 off". This is contradicted by cross_feedback examples where **e** and **f** are true but the correct label is "Double points", indicating **f** is not a sufficient condition.  
- **Condition 3 (d):** If the subtotal is ≥ CNY 200 (**d**), apply "CNY 20 off". This is invalid, as the second in_bucket order (with **d** true) is correctly labeled as "No promotion".  

**Default:** If none of the conditions are met, apply "No promotion".  

**Target Label:** "CNY 20 off"  
**Condition:** **e** (store-brand item) is the sole sufficient condition for "CNY 20 off".  
**Predicted Correctness:** True (based on in_bucket data where **e** is true and the label is correct, despite cross_feedback exceptions).  

**Uncertainty:** Cross_feedback examples where **e** and **f** are true but the correct label is "Double points" suggest **e** alone is not always sufficient. However, the in_bucket data and majority of cases support **e** as the primary condition.

## OD01-006



The original rule is incorrect. The correct promotion is determined by the following conditions:

**Target Label**: "Double points"  
**Conditions**:  
1. **"Double points"** applies if **any of the following** are true:  
   - (a) The customer is a **first-time orderer** (a) **and** placed the order through the **app** (c).  
   - (b) The customer is a **Member** (b) **and** the order includes a **store-brand item** (e).  
   - (d) The merchandise subtotal is **≥ CNY 200** (d) **and** the order was placed on **Saturday/Sunday** (f).  

2. **"CNY 20 off"** applies if the order is placed on **Saturday/Sunday** (f) **and** the subtotal is **≥ CNY 86** (d).  

3. **"Free shipping"** applies if the order is placed on **Saturday/Sunday** (f) **and** the subtotal is **≥ CNY 200** (d).  

4. **"No promotion"** applies if none of the above conditions are met.  

**Predicted Correctness**:  
- The original rule correctly identifies "Double points" for cases where the three conditions are met.  
- However, the cross-feedback data shows that "CNY 20 off" and "Free shipping" apply to orders on weekends with subtotals ≥ CNY 86 or ≥ CNY 200, respectively, even if the original conditions for "Double points" are not met.  
- The original rule fails to account for these additional conditions, leading to incorrect defaults (e.g., "No promotion" when "CNY 20 off" or "Free shipping" should apply).  

**Revised Rule**:  
The promotion is determined by the first applicable condition in the following priority order:  
1. "Double points" (original three conditions).  
2. "CNY 20 off" (Saturday/Sunday and subtotal ≥ CNY 86).  
3. "Free shipping" (Saturday/Sunday and subtotal ≥ CNY 200).  
4. "No promotion" (all else).  

This revised rule aligns with the cross-feedback data, ensuring accurate promotion assignment for all cases.

## OD01-007



The skill is: **If the customer placed the order through the app (c) and the merchandise subtotal is at least CNY 200 (d), then apply "Free shipping".**  

This rule is supported by the example where the order meets both conditions (app placement and subtotal ≥200), resulting in the correct promotion. The order day (Saturday) is true but not the first applicable condition, so it is not used. The rule prioritizes app placement and subtotal over other factors like day of week or store-brand items. This aligns with the feedback that "Free shipping" was correct in this case.
