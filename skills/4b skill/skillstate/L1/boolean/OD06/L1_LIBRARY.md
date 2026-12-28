# L1 Skill Library

## OD06-001



The promotion applied is **"Free shipping"** when the order is placed on Saturday or Sunday (f is true). 

**Skill:** If the order is placed on Saturday or Sunday (f is true), then **"Free shipping"** is applied. 

**Explanation:**  
- The first two orders are placed on Saturday (f is true), but the submitted label "CNY 20 off" is incorrect, indicating the actual promotion was "Free shipping".  
- The third order is on Wednesday (f is false), so the default "No promotion" applies, aligning with the submitted label.  
- The conditions are structured such that **f (order_day is Saturday/Sunday)** directly triggers "Free shipping", while other conditions (e.g., d and f together for "CNY 20 off") do not apply here. This resolves the inconsistency in the first two orders, where the correct promotion is "Free shipping" despite the submitted label being "CNY 20 off".

## OD06-002



The promotion applied in this instance is determined by evaluating the customer's order against specific conditions based on their order history, membership, and other factors. The three conditions are checked in order, and the first true condition determines the promotion. If none apply, the default "No promotion" is used.

**Skill:**  
If the customer is a member, placed the order through the app, and is a first order, the promotion is **"Double points"**. If the order includes a store-brand item and is placed on a Saturday, the promotion is **"Free shipping"**. If the merchandise subtotal is at least CNY 200, the promotion is **"CNY 20 off"**. Otherwise, **"No promotion"** is applied.  

**Rationale:**  
- The first order (a=0) and membership (b=Member) with app usage (c=App) would trigger "Double points" if the subtotal (d) met the threshold. However, in the provided examples, the subtotal (d=86) was below 200, and the order included third-party brands (e=False), so "Double points" was not applicable.  
- The second order included a store-brand item (e=True) and was placed on Saturday (f=True), triggering "Free shipping".  
- The conditions are structured to ensure each of the six facts (a-f) is used exactly once across the three conditions, aligning with the task's constraints.  

**Key Insight:**  
The promotion is not "Double points" in the provided examples because the conditions for "Double points" (a, b, c) are met, but the subtotal (d) and store-brand item (e) factors negate it. The correct promotion in these cases is either "Free shipping" or "No promotion", depending on the specific order details.

## OD06-003



The promotion applied is **"No promotion"**. 

**Skill:** If none of the three conditions (a, b, c, d, e, f) are met, the default promotion is "No promotion". 

**Testable Condition:** If the order meets **none** of the three conditions (a, b, c, d, e, f), then the promotion is "No promotion". 

**Explanation:** All three orders in the input have the submitted label "Free shipping" but are marked as incorrect. This implies the actual promotion is not "Free shipping". The three conditions likely involve combinations of facts (e.g., a and b, c and d, e and f), but none of these combinations apply to all orders. For example, the third order (with c and d true) falls back to the default, and since "Free shipping" is incorrect, the default must be "No promotion". Thus, the correct promotion is "No promotion" when no conditions are met.

## OD06-004



The skill is: If the customer is a Member (b) and the merchandise subtotal is at least CNY 200 (d), then the promotion is **Double points**. This applies when both conditions are true, overriding the default "No promotion". 

**Testable Condition:**  
If **b (Membership status is "Member")** and **d (merchandise subtotal ≥ CNY 200)** are both true, then the promotion is **Double points**. Otherwise, check subsequent conditions or default to "No promotion". 

This rule explains the first order's correct promotion (Double points) and rules out the second order's incorrect "No promotion" submission, as the conditions for the first rule are met in the first case but not the second.

## OD06-005



The promotion applied is **"Double points"** when the customer is a first-time order (a), a member (b), and the order includes a store-brand item (e). This combination satisfies the first condition, triggering the promotion. 

**Skill:**  
If the customer is a first-time order (a), is a member (b), and the order includes a store-brand item (e), then apply **"Double points"**. 

This rule is supported by the example where all three conditions (a, b, e) are true, leading to the correct promotion. Other conditions (like d, f, or c) are not relevant here, as they are not part of the first applicable rule. The rule remains testable by checking whether the combination of a, b, and e is met.

## OD06-006



The promotion applied is **Free shipping** when any of the following conditions are met in order:  
1. **(d or e)**: The merchandise subtotal is at least CNY 200 **or** the order includes a store-brand item.  
2. **(f or c)**: The order was placed on Saturday/Sunday **or** through the app.  
3. **(a or b)**: The customer is a first-order customer **or** a member.  

If none of these conditions are true, the default is **No promotion**.  

**Key Insight**: All six orders in the dataset satisfy the first condition (d or e), triggering **Free shipping**. This aligns with the observed correct label for all cases. The structure ensures that the first valid condition (d or e) is prioritized, while subsequent conditions (f or c, a or b) act as fallbacks if the first fails.

## OD06-007



The promotion applied is **"No promotion"** when none of the following conditions are met:  
1. **a (first order) AND d (subtotal ≥ CNY 200)**  
2. **b (member) AND e (store-brand item)**  
3. **c (app order) AND f (Saturday/Sunday)**  

If any of these combinations are true, a different promotion would apply. Otherwise, the default is **"No promotion"**. This aligns with the example where all three conditions are false, leading to the correct label.  

**Testable Condition:**  
If **(a AND d) OR (b AND e) OR (c AND f)** is false, then the promotion is **"No promotion"**.  

**Rejection:** This rule excludes "No promotion" when at least one of the three conditions is true.
