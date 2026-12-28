# L1 Skill Library

## OD08-001



The promotion applied is **"No promotion"** when none of the three conditions are met. The conditions are structured as follows:  
- **Condition 1**: If the customer is a member (b) and the order was placed via app (c), apply "Double points".  
- **Condition 2**: If the order was placed on Saturday (f) and the subtotal is ≥ CNY 200 (d), apply "Free shipping".  
- **Condition 3**: If the order is a first order (a) or includes a store-brand item (e), apply "CNY 20 off".  

In the given example, **none of these conditions are true** (b is true but c is false; d is true but e is false; f is true but a is false). Thus, the default **"No promotion"** applies. This pattern holds when the three conditions fail to trigger, regardless of individual facts being true.  

**Testable Condition**:  
If **none of the three conditions** (b ∧ c, f ∧ d, a ∨ e) are met, then the promotion is **"No promotion"**.

## OD08-002



The promotion applied is determined by the following conditions:  
- **If the merchandise subtotal is at least CNY 200 (d)**, the promotion is **"CNY 20 off"**.  
- **If the order includes a store-brand item (e)**, the promotion is **"CNY 20 off"**.  
- **If the order was placed on a weekend (f)**, the promotion is **"Free shipping"**.  
- **Otherwise**, the promotion is **"No promotion"**.  

This logic prioritizes the conditions in order, applying the first true condition. The "Double points" promotion is not valid for any of the provided orders, as all submissions for it were incorrect. The correct promotions align with the criteria of subtotal, store-brand items, or weekend orders.

## OD08-003



The promotion applied by the store is determined by evaluating three conditions in sequence:  
1. **If the customer is a first-time order (a) and a member (b)**, apply **"Double points"**.  
2. **If the order was placed via the app (c) and the subtotal is at least CNY 200 (d)**, apply **"CNY 20 off"**.  
3. **If the order includes a store-brand item (e) and was placed on a weekend (f)**, apply **"No promotion"**.  
If none of these conditions are met, the default is **"Free shipping"**.  

This rule aligns with the observed data:  
- The first order (a and b true) triggered "Double points" (correct label ≠ "Free shipping").  
- The second order (c and d true) triggered "CNY 20 off" (correct label ≠ "Free shipping").  
- The third order (e and f true) triggered "No promotion" (correct label ≠ "Free shipping").  

The logic prioritizes conditions involving membership, app usage, and store-brand items, reflecting the store’s strategy to reward loyalty, app users, and specific product categories.

## OD08-004



The skill is: **If the order includes a store-brand item (e), then the promotion is not "No promotion".**  

**Testable condition:**  
If the order includes a store-brand item (e), then the submitted label "No promotion" is incorrect, and the correct promotion must be one of the other options ("Double points", "CNY 20 off", or "Free shipping").  

**Rationale:**  
In the provided example, the order includes a store-brand item (e is true), and the submitted label "No promotion" was incorrect. This implies that the presence of a store-brand item (e) triggers a promotion other than "No promotion". The three conditions in the task structure are evaluated in order, and since e is true, the first applicable condition (e) overrides the default. The feedback confirms that "No promotion" is invalid in this case, so the promotion must be one of the other three options. This rule applies when e is true, regardless of other facts.

## OD08-005



The promotion applied is **"CNY 20 off"** when any of the following conditions are true:  
- The customer is a first-time order (a),  
- The customer is a member (b),  
- The order was placed through the app (c).  

This rule applies because all four observed orders meet at least one of these conditions, and the correct label for each is "CNY 20 off". The default promotion ("No promotion") is only used when none of these conditions are met. The other facts (d, e, f) are not directly tied to the promotion in this case, as the conditions are satisfied by a, b, or c in all cases.  

**Testable condition**: If **a (first order)**, **b (member)**, or **c (app)** is true, then the promotion is **"CNY 20 off"**.

## OD08-006



The promotion applied is **"Free shipping"** when the merchandise subtotal meets the threshold of **CNY 200** (d). This is determined by evaluating the first true condition in the sequence of checks. 

**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (**d**), then the promotion is **"Free shipping"**. This applies even when other conditions (like being a member or placing the order via the app) are false, as the first true condition (d) directly triggers the promotion. 

**Rationale:**  
- The first order meets **d** (subtotal ≥ 200) and is correctly labeled "Free shipping".  
- The second order also meets **d** and would similarly trigger "Free shipping".  
- The third order (membership status "Member") would fall under a different condition (b), but the first true condition here is **d**.  
- The fourth order (first order, a = true) would trigger "Double points" if a were a condition, but **d** is still true and overrides it.  

This rule aligns with the observed correct outcomes for the first order and is consistent with the structure of the conditions.

## OD08-007



The promotion applied is **"No promotion"** when none of the three conditions are met. The conditions are structured to prioritize specific scenarios, but in this case, all three conditions fail for both orders. 

**Skill:**  
If the merchandise subtotal is below CNY 200 (d is false), the order does not include a store-brand item (e is false), and the order is not placed on a weekend (f is false), then the promotion is **"No promotion"**. 

**Explanation:**  
- **Condition 1:** If the customer is a regular customer (a is false) and the order is placed via the app (c is true), but the subtotal is below 200 (d is false), the promotion is not triggered.  
- **Condition 2:** If the customer is a member (b is true) and the order includes a store-brand item (e is true), but the order is not on a weekend (f is false), the promotion is not applied.  
- **Condition 3:** If the subtotal is below 200 (d is false) and the order is on a weekend (f is false), the promotion defaults to "No promotion".  

Since all three conditions are false for both orders, the default **"No promotion"** applies.
