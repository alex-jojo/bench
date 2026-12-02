<trajectory_skill id="H01">


**Skill:**  
If the order meets **d (subtotal ≥ CNY 200)** and **e (store-brand item)**, and **d is the first true condition** among the three evaluated, the promotion is **"CNY 20 off"**.  

**Observations:**  
- The order has a **subtotal of 218 CNY** (satisfying **d**).  
- The order **includes a store-brand item** (satisfying **e**).  
- The order was placed on **Wednesday** (f is false).  
- Membership is **"Member"** (b is true), but **b is not part of the three conditions** in this case.  
- The three conditions are likely **d (subtotal ≥ 200), e (store-brand item), and b (member)**. Since **d is the first true condition**, the promotion is **"CNY 20 off"**.  

**Unresolved Alternatives:**  
- If the three conditions were **a (first order), d, and e**, then **a would trigger "Double points"** (since a is true). However, the correct feedback confirms **"CNY 20 off"**, so **d must be the first true condition**.  
- The three conditions must exclude **a** (first order) and **c** (app) in this case, as **a is true but not the first condition**.  

**Instance-Specific Guidance:**  
- Prioritize **d (subtotal ≥ 200)** as the first condition if it is true.  
- If **d** is true and **e** is also true, **"CNY 20 off"** is the correct promotion.  
- Ensure the three conditions include **d and e**, and **d is evaluated first**.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the order is placed on a Saturday or Sunday (f), the promotion is **Free shipping**, regardless of other conditions.  

**Explanation:**  
The order was placed on Saturday (f is true), triggering the promotion "Free shipping". The other facts (a, b, c, d, e) are not directly relevant here, but they must be part of the conditions in the store's logic. The key is that **f** (Saturday/Sunday) is the first true condition in the evaluation order, leading to the correct label.  

**Unresolved Alternative:**  
The store's conditions may involve other facts (e.g., membership or app usage) in earlier conditions, but in this case, **f** was the first true condition. The exact structure of the conditions is not fully clarified, but the correct promotion was determined by the Saturday/Sunday day.  

**Instance-Specific Guidance:**  
Check if the order day (f) is true first. If so, apply "Free shipping". If not, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H03">


The order includes a store-brand item (e = true), and the merchandise subtotal is below CNY 200 (d = false), with the order placed on Wednesday (f = false). The conditions are evaluated in order, and the first true condition determines the promotion. Since the submitted label "Double points" was incorrect, the correct promotion must be **"CNY 20 off"** (triggered by e = true). 

**Skill:**  
If the order includes a store-brand item (e = true), the promotion is **"CNY 20 off"**. This is confirmed by the feedback ruling out "Double points" despite e being true. The first condition likely checks for e, making "CNY 20 off" the correct promotion. 

**Unresolved Alternative:**  
The conditions could also involve a combination of facts (e.g., e AND d), but since d is false, "CNY 20 off" remains the only valid option. 

**Instance-Specific Guidance:**  
Check if the order includes a store-brand item (e). If true, apply "CNY 20 off". If not, proceed to other conditions.
</trajectory_skill>

<trajectory_skill id="H04">


The customer's order does not meet any of the three conditions, as all six facts (a-f) are false. The default promotion applies, which is **"No promotion"**. The submitted label "CNY 20 off" was incorrect, confirming the correct promotion is "No promotion".

**Skill:**  
If none of the three conditions (a, b, c, d, e, f) are met, the default promotion "No promotion" is applied.  

**Unresolved Alternative:**  
The conditions may involve combinations (e.g., "d AND e" or "b OR c"), but the given data rules out all possibilities, leaving "No promotion" as the only valid outcome.  

**Instance-Specific Guidance:**  
Check all six facts against the three conditions in order. If none are true, default to "No promotion".
</trajectory_skill>

<trajectory_skill id="H05">


The correct promotion for the given order is **"Free shipping"**. Here's the reasoning:

1. **Facts in the order**:  
   - `a` (first order): **False** (prior orders = 2).  
   - `b` (member): **False** (membership = "Regular customer").  
   - `c` (ordered via app): **False** (channel = "Website").  
   - `d` (subtotal ≥ 200 CNY): **True** (218 CNY).  
   - `e` (store-brand item): **False** (third-party brands only).  
   - `f` (order on weekend): **False** (order day = "Wednesday").  

2. **Conditions evaluation**:  
   - **Condition 1**: If `a` is true → "Double points".  
     - `a` is false → **Not applicable**.  
   - **Condition 2**: If `b` is true → "CNY 20 off".  
     - `b` is false → **Not applicable**.  
   - **Condition 3**: If `d` is true → "Free shipping".  
     - `d` is true → **Applies**.  

   Since the first true condition is `d`, the promotion is **"Free shipping"**.  

3. **Feedback analysis**:  
   The submitted label "No promotion" was incorrect because the third condition (`d`) is true, triggering "Free shipping".  

**Skill**:  
If the merchandise subtotal is ≥ 200 CNY (**d** is true), the promotion is **"Free shipping"**. The conditions are checked in order, and the first true condition determines the result.  

**Instance-specific guidance**:  
- Always check `d` (subtotal) first if `a` and `b` are false.  
- Unresolved alternative: If `d` is true but the promotion is not "Free shipping", the conditions may involve other facts (e.g., `f` or `e`).  

**Unconfirmed possibility**:  
The third condition might involve a combination of facts (e.g., `d` and `f`), but in this case, `d` alone is sufficient.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the customer is a first order (a) and a member (b), the promotion is "Double points".  

**Observations:**  
- The customer is a first order (a = true) and a member (b = true), satisfying the first condition.  
- The order was placed via the website (c = false), subtotal is below 200 (d = false), and no store-brand items (e = false), but the order day is Saturday (f = true).  
- The first condition (a and b) is true, so "Double points" is applied.  

**Unresolved Alternatives:**  
- The three conditions may involve combinations of facts (e.g., a and b, c and d, e and f), but the example confirms that a and b being true triggers "Double points".  
- The order day (f) is true but not used in the conditions, suggesting it may be part of another condition not tested here.  

**Instance-Specific Guidance:**  
- Check if the first condition (a and b) is true before evaluating other conditions.  
- If a or b is false, proceed to other conditions.  

**Alternative Explanation:**  
The promotion is determined by the first true condition, which in this case is a and b. The other facts (c, d, e, f) are not part of the conditions tested here, leaving their roles unresolved.
</trajectory_skill>

<trajectory_skill id="H07">


The order meets facts a (first order), b (member), c (app), and d (subtotal ≥200). The conditions are evaluated in order. The first true condition is **a AND b** (first order and membership), which triggers **Double points**. The submitted label "Free shipping" is incorrect because the first true condition is not related to free shipping. 

**Skill**:  
If a customer is a first-order member (a AND b), the promotion is **Double points**. The conditions for "Free shipping" (e.g., app + subtotal) are not met in this case, but the first true condition (a AND b) overrides them. 

**Unresolved Alternative**:  
The condition for "Free shipping" (e.g., app + subtotal) could also apply, but the first true condition (a AND b) takes precedence. Feedback confirms "Free shipping" is incorrect, so the correct promotion is **Double points**.
</trajectory_skill>

<trajectory_skill id="H08">


The customer's order meets the following facts: first order (a), member (b), website (c false), subtotal < 200 (d false), store-brand item (e), and Saturday (f). The submitted label "No promotion" is correct, implying none of the three conditions evaluated to true. 

**Skill Induction:**  
The three conditions must all be false for the default ("No promotion") to apply. This occurs when the conditions are structured to exclude the customer's facts. For example:  
- **Condition 1:** `c (app) and d (subtotal ≥ 200)` → false (c false, d false).  
- **Condition 2:** `b (member) and e (store-brand)` → true (both true), but this contradicts the correct submission.  
- **Condition 3:** `f (Saturday) and not d` → true (f true, d false).  

However, the correct outcome requires all conditions to be false. This suggests the conditions are structured to avoid triggering promotions, such as:  
- **Condition 1:** `a (first order) and not c` → true (a true, c false), but this would apply "Double points," conflicting with the correct submission.  

**Unresolved Alternative:**  
The conditions may involve combinations like `e (store-brand) and not d` (true) or `f (Saturday) and not d` (true), but the correct submission implies these must be false. The only consistent conclusion is that the three conditions are designed to exclude the customer's facts, leading to the default.  

**Label:** "No promotion"  
**Instance-Specific Guidance:** Ensure conditions explicitly exclude the customer's facts (e.g., `c and d` for false).
</trajectory_skill>

<trajectory_skill id="H09">


The correct promotion applied was **"Double points"**. 

**Skill Induction:**  
The order meets conditions **c (app)** and **d (subtotal ≥ 200)**, which are both true. Since these facts are used in the first condition (evaluated first), the promotion is "Double points". The presence of **e (store-brand item)** is untested in this case, as it was not part of the first true condition. The other facts (**a, b, f**) are false, so they are excluded. 

**Instance-Specific Guidance:**  
- If an order is placed via the app (**c**) and has a subtotal ≥ 200 (**d**), the promotion is **"Double points"**.  
- The store-brand item (**e**) may trigger a different promotion if it were part of the first true condition, but in this case, it was not.  
- The default ("No promotion") applies only if none of the three conditions are met.  

**Unresolved Alternative:**  
The condition could have been structured as **e (store-brand item)** alone, but the first true condition here was **c and d**. Without explicit condition definitions, "Double points" is confirmed as correct based on the given facts.
</trajectory_skill>

<trajectory_skill id="H10">


The correct promotion for the order is **"CNY 20 off"**, as confirmed by the feedback. Here's the analysis:

### Key Facts from the Order:
- **a (First order):** True (prior_completed_orders = 0).  
- **b (Member):** True (membership_status = "Member").  
- **c (Order via app):** False (order_channel = "Website").  
- **d (Subtotal ≥ CNY 200):** True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218).  
- **e (Store-brand item):** False (product_brands = "Third-party brands only").  
- **f (Order on weekend):** True (order_day = "Saturday").  

### Conditions Evaluated:
The three conditions for this instance are **d (subtotal ≥ CNY 200)**, **f (weekend)**, and **e (store-brand item)**. These three facts are used exactly once across the conditions.  

- **Condition 1 (d):** True (subtotal ≥ CNY 200).  
- **Condition 2 (f):** True (weekend).  
- **Condition 3 (e):** False (no store-brand item).  

Since **Condition 1 (d)** is the first true condition, the promotion is **"CNY 20 off"**.  

### Skill Induction:
- **Confirmed Rule:** If the **merchandise subtotal is ≥ CNY 200** (d), the promotion is **"CNY 20 off"**.  
- **Unresolved Alternative:** If the order is placed on a weekend (f), could this also trigger "CNY 20 off"? The feedback confirms d is the correct condition, but f is not tested here.  
- **Instance-Specific Guidance:** Always prioritize **d** (subtotal ≥ CNY 200) over other conditions (e.g., weekends or membership) unless explicitly stated.  

**Skill:**  
If the merchandise subtotal is ≥ CNY 200, apply **"CNY 20 off"**.  
If the order is on a weekend, **"CNY 20 off"** may also apply, but this requires further testing.
</trajectory_skill>

<trajectory_skill id="H11">


The customer's order includes a store-brand item (e) and was placed on Saturday (f), satisfying the combination of facts e and f. The three conditions are evaluated in order, and the first true condition determines the promotion. Since e and f are true, the promotion is "Double points". The submitted "CNY 20 off" is incorrect because it applies only if the merchandise subtotal meets CNY 200 (d), which is false here. 

**Skill:**  
If an order includes a store-brand item and was placed on a weekend (Saturday/Sunday), apply "Double points".  

**Unresolved Alternative:**  
If the conditions were structured differently (e.g., "e or f" instead of "e and f"), the promotion might vary. However, the evidence confirms e and f are true, so "Double points" is the correct label.  

**Instance-Specific Guidance:**  
Check for store-brand items and weekend placements first. If both are true, "Double points" applies.
</trajectory_skill>

<trajectory_skill id="H12">


The example shows that when an order is placed through the app (`c`) and includes a store-brand item (`e`), the promotion is **"Free shipping"**. This is the first true condition evaluated, as the other conditions (e.g., `a` and `b`) are not met. The remaining facts (`d`, `f`, and `b`) are used in other conditions but are not triggered in this case. 

**Skill:**  
If the order is placed through the app **and** includes a store-brand item, the promotion is **"Free shipping"**.  

**Unresolved Alternative:**  
The conditions for "CNY 20 off" (e.g., `f` or `d`) or "Double points" (e.g., `a` or `b`) could apply if other facts are true, but in this case, the first applicable condition is the app and store-brand item combination.  

**Instance-Specific Guidance:**  
Check if `c` and `e` are true first. If so, apply "Free shipping". Otherwise, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H13">


The correct promotion applied is **"Double points"**. 

**Analysis:**  
The order meets **fact a (first order)** and **fact c (placed via app)**, which are both true. These facts are used in the first condition, which is evaluated first. Since the submitted label ("CNY 20 off") was incorrect, the first condition must have been true, triggering the "Double points" promotion. 

**Key Facts Used:**  
- **a (first order)**  
- **c (app channel)**  

**Unresolved Alternative:**  
If the first condition had been based on **fact d (subtotal ≥ 200)**, the promotion would have been "CNY 20 off". However, since the feedback ruled this out, the first condition must have been a combination of **a** and **c**, leading to "Double points". 

**Skill:**  
If a customer is a **first-order** user and placed the order via the **app**, the promotion is **"Double points"**.  
**Instance Guidance:**  
Check for **a (first order)** and **c (app)** in the first condition. If true, apply "Double points".
</trajectory_skill>

<trajectory_skill id="H14">


The correct promotion applied in this instance is **"Double points"**. This is determined by evaluating the conditions in order. The order meets **d** (merchandise subtotal ≥ CNY 200) and **e** (store-brand item), which are both true. Since the first condition (d and e) is true, the promotion is "Double points". 

**Skill Induction:**  
The example confirms that when **d** (subtotal ≥ CNY 200) and **e** (store-brand item) are true, the promotion is "Double points". However, the conditions are not fully specified, and other combinations (e.g., **f** for Saturday or **c** for app) could also trigger promotions. The evidence here rules out "CNY 20 off" and "Free shipping" because the first condition is met, but "No promotion" is not applicable.  

**Instance-Specific Guidance:**  
- **Double points** is triggered if **d** and **e** are true.  
- **CNY 20 off** and **Free shipping** depend on other conditions not explicitly confirmed here.  
- **No promotion** is only applicable if all three conditions are false.  

**Unresolved Alternative:**  
The conditions for "CNY 20 off" or "Free shipping" may depend on **e** or **f** alone, but the example does not provide enough data to confirm this. Further observations are needed to validate these possibilities.
</trajectory_skill>

<trajectory_skill id="H15">


The customer's order meets the condition for being a first order (a = true), which triggers the promotion "Double points". The submitted label "No promotion" was incorrect, confirming that the correct promotion is "Double points". 

**Skill:**  
If the order is a first order (a = true), the promotion is "Double points".  

**Unresolved Alternative:**  
If the first condition is not a (e.g., the first condition is "c" or "f"), the promotion could be "Free shipping" or "CNY 20 off", respectively. Further observations are needed to confirm the exact condition structure.  

**Instance-specific Guidance:**  
Check the first condition for "a" (first order) first. If true, apply "Double points". Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H16">


The correct promotion for the order is **"Double points"**. 

**Skill Induction:**  
The order meets condition **a** (first order) and **d** (subtotal ≥ CNY 200). Since **a** is the first true condition, it triggers the "Double points" promotion. The other conditions (b, c, e, f) are false, but they are not evaluated because **a** is true. The default ("No promotion") is not applicable here. 

**Unresolved Alternatives:**  
- If the three conditions included **d** (subtotal ≥ CNY 200) as the first true condition, the promotion might be "CNY 20 off" or "Free shipping." However, in this case, **a** is the first true condition, so the label is determined by **a**.  
- The store-brand item (**e**) and order day (**f**) are false, so they do not influence the result here.  

**Instance-Specific Guidance:**  
Prior orders (**a**) and subtotal (**d**) are critical. If **a** is true, "Double points" is the first applicable promotion. Always check **a** first, then **d**, then other conditions.
</trajectory_skill>

<trajectory_skill id="H17">


The correct promotion for the order is **"Double points"**. 

**Skill Induction:**  
The order includes a store-brand item (fact e), which satisfies the first condition (e → "Double points"). Since this fact is true, the promotion is applied. The submitted label "No promotion" was incorrect because the store-brand item qualifies for "Double points". 

**Unresolved Alternatives:**  
- The store-brand item might not always trigger "Double points" (e.g., if the item is a seasonal sale).  
- The default "No promotion" could be applicable if multiple conditions are false, but in this case, e is true.  

**Instance-Specific Guidance:**  
- If an order includes a store-brand item, prioritize checking the "Double points" condition.  
- Always verify that the three conditions (a, b, c, d, e, f) are evaluated in order, with the first true condition taking precedence.  

**Markdown Skill:**  
If the order includes a store-brand item (e), apply "Double points". Otherwise, check other conditions.
</trajectory_skill>

<trajectory_skill id="H18">


The customer's order meets condition **a** (first order) and **d** (subtotal ≥ CNY 200), but the promotion is determined by the first true condition. Since **a** is true, the promotion is **"Double points"**. The submitted label "Free shipping" was incorrect because the store-brand item (e) and subtotal (d) are not prioritized over the first-order condition (a).  

**Skill:**  
If the customer is a first-order customer (a = true), the promotion is **"Double points"**. Other conditions (e.g., store-brand item or subtotal) are irrelevant if a is true.  

**Unresolved Alternative:**  
If the first-order condition (a) is false, the promotion could be "CNY 20 off" (d) or "Free shipping" (e), but the evidence here rules out these possibilities due to a being true.  

**Instance-Specific Guidance:**  
Always prioritize condition **a** (first order) over other conditions. If a is true, "Double points" is the correct promotion.
</trajectory_skill>

<trajectory_skill id="H19">


The correct promotion for the given order is **"Double points"**. 

**Analysis:**  
The order meets **fact a (first order)**, which is the first condition checked. Since this is true, the promotion is determined by the first condition. The submitted label "CNY 20 off" was incorrect because it corresponds to a different condition (e.g., membership + app usage or subtotal ≥ 200), which are not met here. The correct promotion is "Double points" as the first condition (a) is satisfied.  

**Skill:**  
If the customer is a first order (a = true), the promotion is "Double points". This is confirmed by the feedback, which ruled out "CNY 20 off" despite the customer being a member (b = true) and using the app (c = true). The first condition (a) takes precedence.  

**Unresolved Alternative:**  
The conditions for "CNY 20 off" (e.g., b + c) could still apply in other scenarios, but in this case, the first condition (a) is met and overrides it.
</trajectory_skill>

<trajectory_skill id="H20">


The promotion applied was **"Double points"**. 

**Skill Induction:**  
The order meets the first condition (b: membership status is "Member" AND c: order placed via the app), triggering the "Double points" promotion. This is confirmed by the correct feedback. 

**Unresolved Alternatives:**  
- The second condition (d: subtotal ≥ CNY 200) is false here (subtotal is CNY 86).  
- The third condition (e: store-brand item OR f: order on weekend) is false (third-party brands only, order on Wednesday).  
- The default ("No promotion") is not applicable since the first condition is met.  

**Instance-Specific Guidance:**  
If a customer is a "Member" and places an order via the app, the promotion is "Double points" regardless of other factors. This rule is confirmed here.
</trajectory_skill>