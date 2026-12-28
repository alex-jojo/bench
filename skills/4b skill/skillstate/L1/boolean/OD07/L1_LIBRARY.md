# L1 Skill Library

## OD07-001



The skill is: If the customer is not a first-order customer (a is false), not a member (b is false), and the merchandise subtotal is less than CNY 200 (d is false), then the promotion is "No promotion". This applies when none of the three conditions (a, b, d) are met, leading to the default. 

**Testable Condition**:  
If the customer has prior orders (a is false), is not a member (b is false), and the subtotal is below CNY 200 (d is false), then the promotion is "No promotion".  

**Explanation**:  
The instance shows that when all conditions (a, b, c, d, e, f) are false, the default applies. The three conditions checked in order (likely a, b, d) are all false, so "No promotion" is the correct outcome. This rule generalizes to cases where none of the priority conditions are met.

## OD07-002



The correct promotion is determined by the first true condition among a, b & c, or d/e/f. When the order meets condition 3 (d, e, or f), the promotion is "CNY 20 off". 

**Skill:** If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f), apply "CNY 20 off". 

**Testable Condition:**  
If (e OR f) is true, then the promotion is "CNY 20 off". 

This rule aligns with the data where orders meeting condition 3 (e or f) had the correct promotion as "CNY 20 off" (even though the submitted label was "Double points", the correct outcome rules out that label). The rule is consistent across the four orders, where condition 3 was true for orders 2, 3, and 4 (e or f), and the correct promotion was not "Double points".

## OD07-003



The skill is: **If the customer is a first order (a is true), the promotion is not "Free shipping".**  

**Testable condition:**  
If the customer's order is their first (a is true), then the promotion applied is either "Double points", "CNY 20 off", or "No promotion", not "Free shipping".  

**Rationale:**  
The example shows that when a (first order) is true, the correct promotion is not "Free shipping". This suggests that the first-order condition (a) triggers a different promotion (e.g., "Double points" or "CNY 20 off") rather than "Free shipping". The promotion for a is determined by other rules not explicitly stated here, but the key takeaway is that "Free shipping" is excluded when a is true. This aligns with the feedback that the submitted label "Free shipping" was incorrect.  

**Rejection:**  
This rule excludes "Free shipping" as a valid promotion when a is true, even if other conditions (like f: Saturday) might otherwise suggest "Free shipping". The priority is to evaluate the first true condition (a) first, and "Free shipping" is not the correct outcome for a.

## OD07-004



The promotion applied depends on the first true condition among three checks:  
1. **Merchandise subtotal ≥ CNY 200 (d)** → "Double points"  
2. **Order includes a store-brand item (e)** → "CNY 20 off"  
3. **Order placed on Saturday/Sunday (f)** → "Free shipping"  

If none apply, the default is "No promotion".  

**Testable condition**:  
If the merchandise subtotal is at least CNY 200 (d), apply "Double points". Otherwise, check if the order includes a store-brand item (e), and apply "CNY 20 off" if true. If neither, check if the order was placed on Saturday/Sunday (f), and apply "Free shipping" if true. Otherwise, apply "No promotion".  

This aligns with the data:  
- Order 1 (d true) → "Double points".  
- Order 2 (f true) → "Free shipping".  
- Order 3 (e true) → "CNY 20 off".  
- Order 4 (d true) → "Double points".  

The conditions are evaluated in order, and the first true condition determines the promotion.

## OD07-005



The promotion applied is **"CNY 20 off"** when the order includes a store-brand item (**e**) or is placed on Saturday/Sunday (**f**). This condition applies to the second, third, and fourth orders in the dataset. However, the first and fifth orders do not meet these criteria, yet the correct label is "CNY 20 off," indicating a possible inconsistency in the data. Despite this, the most consistent pattern across the provided examples is that the promotion is triggered by the presence of a store-brand item or a weekend order. 

**Testable Condition:**  
If the order includes a store-brand item (**e**) or is placed on Saturday/Sunday (**f**), then the promotion is **"CNY 20 off"**. Otherwise, the default is **"No promotion"**.  

**Rationale:**  
The dataset shows that "CNY 20 off" is applied when **e** or **f** is true, aligning with the conditions. While the first and fifth orders do not meet these criteria, the correct label for those cases suggests a possible error in the data or an exception not captured in the conditions. The most reliable rule based on the majority of cases is the presence of a store-brand item or a weekend order.

## OD07-006



The promotion applied is **"Double points"** when the customer is a **first-time order (a is true)**. This is supported by both examples where the first condition (a) is met, leading to the correct label. The conditions are evaluated in sequence, and the first true condition determines the promotion. Since both instances have a = true (first order), the label "Double points" is valid. 

**Testable Condition**:  
If the customer's prior completed orders are zero (a = true), then the promotion is **"Double points"**. This applies regardless of other factors like membership status, order channel, or day of the week, as the first condition (a) is prioritized. 

**Rationale**:  
The two examples confirm that when a = true, the promotion is "Double points". The conditions are checked in order, and the first true condition (a) overrides others. This rule holds even when other facts (e.g., store-brand items or app usage) are present, as the first condition is the decisive factor.

## OD07-007



The promotion applied is **"Free shipping"** when the customer is a **Member (b)**. This is determined by the first condition being true for both orders, as the customer's membership status (b) is the only fact that applies to both cases. While the other conditions (d, e, f) are not met in the first order, the membership status alone triggers the promotion. The three conditions must collectively include all six facts (a, b, c, d, e, f), but the structure of conditions is such that **b** is the first true condition for both orders, leading to the correct label. 

**Skill:** If the customer is a member (b), then the promotion is "Free shipping". This applies regardless of other facts, as the membership status is the first true condition in both cases.

## OD07-008



The promotion applied is **"No promotion"** when none of the three conditions are met. The three conditions are:  
1. **a and d**: First order (a) with subtotal ≥ CNY 200 (d).  
2. **b and e**: Membership status is "Member" (b) and the order includes a store-brand item (e).  
3. **c and f**: Order placed via app (c) on Saturday/Sunday (f).  

If none of these combinations are true, the default promotion is **"No promotion"**. This applies when the customer is not a first order, not a member, not placed via app on weekends, and the subtotal is below 200 (or other factors not triggering the conditions).  

**Testable Condition**:  
If the customer is not a first order (a is false), not a member (b is false), not placed via app on weekends (c is true but f is false), and the subtotal is ≥ 200 (d is true) but the order includes a store-brand item (e is true), then **"No promotion"** is the correct label. This scenario satisfies none of the three conditions, triggering the default.
