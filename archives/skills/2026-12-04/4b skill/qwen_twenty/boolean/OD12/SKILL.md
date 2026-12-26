<trajectory_skill id="H01">


**Skill:**  
The promotion is determined by the first true condition among three specific rules. If the customer has a first order (a) and is a member (b), the promotion is **"Double points"**. If the order is placed via the app (c) and the subtotal is ≥CNY 200 (d), the promotion is **"Free shipping"**. If the order includes a store-brand item (e) or is placed on weekends (f), the promotion is **"CNY 20 off"**. If none apply, the default is **"No promotion"**.  

**Analysis for this case:**  
- **a (first order):** True (prior_completed_orders = 0).  
- **b (member):** True (membership_status = "Member").  
- **c (app):** True (order_channel = "App").  
- **d (subtotal ≥200):** True (218 CNY).  
- **e (store-brand item):** False (product_brands = "Third-party brands only").  
- **f (weekend):** False (order_day = "Wednesday").  

**Conditions evaluated:**  
1. **a AND b (first order + member):** True → **"Double points"**.  
2. **c AND d (app + subtotal ≥200):** True → **"Free shipping"** (but this is not the first true condition).  
3. **e OR f (store-brand + weekend):** False.  

**Feedback:**  
The submitted label **"Free shipping"** was incorrect. The correct promotion is **"Double points"** because the first true condition (a AND b) applies.  

**Unresolved Alternative:**  
If the first condition were **d (subtotal ≥200)**, the promotion would be "Free shipping". However, since **a AND b** is true and checked first, "Double points" is the correct label.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **a (first order)** and **b (member)** first. If these are true, "Double points" is the promotion. Subsequent conditions (e.g., d for subtotal) only apply if earlier conditions are false.
</trajectory_skill>

<trajectory_skill id="H02">


The example shows that when the customer is a first-order (a = true), the promotion applied is "CNY 20 off". This contradicts the initial assumption that "Double points" would be the default for a first order. The conditions likely prioritize **a (first order)** as the first check, mapping directly to "CNY 20 off", while **b (member) and c (app)** together trigger "Double points", and **d/e/f** trigger "Free shipping". The default is "No promotion" when none of the conditions apply.

**Skill:**  
If the customer is a first-order (a = true), the promotion is **"CNY 20 off"**. However, this is an untested possibility, as the conditions may not align with typical expectations. The example confirms this label is correct for this instance, but other configurations (e.g., "Double points" for a = true) remain unresolved.  

**Unresolved Alternatives:**  
- Could the first condition (a) map to "Double points" instead?  
- Could the second condition (b and c) map to "CNY 20 off"?  

**Guidance:**  
Prioritize **a (first order)** as the first condition, but verify that the promotion label matches the example's outcome. The example confirms "CNY 20 off" is valid for a = true, but other mappings require further observations.
</trajectory_skill>

<trajectory_skill id="H03">


The correct promotion applied to the order is **"Double points"**. 

**Analysis:**  
The customer is a "Member" (b) and placed the order via the app (c), satisfying the condition **(b and c)**, which maps to "Double points". The other conditions (d, e, f) are also true, but since the first true condition in the evaluation order is **(b and c)**, the promotion is determined by this. The submission of "Free shipping" was incorrect, indicating that the first true condition was not the one associated with "Free shipping". 

**Unresolved Alternative:**  
If the conditions were ordered such that **(d and e)** (subtotal ≥ 200 and store-brand item) was checked first, "CNY 20 off" could also be valid. However, the evidence supports **(b and c)** as the first true condition. 

**Skill:**  
If a customer is a "Member" and placed the order via the app, apply **"Double points"**.  
**Instance-specific guidance:**  
- Check "Member" and "App" as the first condition.  
- If unresolved, prioritize conditions involving membership and app usage.
</trajectory_skill>

<trajectory_skill id="H04">


The observed instance meets condition **a (first order)** and **d (subtotal ≥ CNY 200)**, triggering the "CNY 20 off" promotion. This aligns with the correct feedback.  

**Skill:**  
If a customer is a **first-order user** and has a **merchandise subtotal ≥ CNY 200**, the promotion is **"CNY 20 off"**.  

**Untested possibility:**  
The condition could also involve **membership status (b)** and **store-brand items (e)** for "Double points," but this case does not meet those.  

**Instance-specific guidance:**  
- **a (first order)** and **d (subtotal ≥ CNY 200)** are the key factors here.  
- **b (member)** and **e (store-brand)** are untested in this case.  
- **c (app)** and **f (weekend)** are irrelevant here.  

**Unresolved alternative:**  
If the first condition had included **b (member)** instead of **a (first order)**, the promotion might differ. However, the evidence confirms the current rule.
</trajectory_skill>

<trajectory_skill id="H05">


The example shows that the customer is a member (b), placed via app (c), includes a store-brand item (e), and ordered on Saturday (f). The subtotal is below 200 (d is false). The three conditions likely evaluate as:

1. **Condition 1**: (b AND c) → Member and app → False (only b is true, c is true, but AND requires both).  
2. **Condition 2**: (e AND f) → Store-brand and weekend → True (both e and f are true).  

Since the first true condition is **Condition 2**, the promotion corresponds to **store-brand + weekend**. The correct label is **"CNY 20 off"** (as store-brand items often qualify for discounts).  

**Skill**:  
If an order includes a store-brand item **and** is placed on a weekend, apply **"CNY 20 off"**.  

**Unresolved alternative**: Could "Free shipping" also apply for weekend orders? The example’s feedback rules out "No promotion," but the conditions and facts do not explicitly link "Free shipping" to weekend orders. The evidence supports "CNY 20 off" as the first true condition.
</trajectory_skill>

<trajectory_skill id="H06">


The example order has a first-time customer (a), app order (c), and subtotal ≥200 (d). The submitted label "CNY 20 off" was incorrect, indicating the correct promotion is not tied to the subtotal. The conditions likely prioritize **a (first order)** as the first true condition, triggering **"Double points"**. 

**Skill:**  
If the customer is a first-time orderer (a), the promotion is **"Double points"**. If the order is via app (c) or subtotal ≥200 (d), these conditions are evaluated only if a is false. The default is **"No promotion"** if none apply.  

**Unresolved Alternative:**  
The conditions could also prioritize app orders (c) over first-time status (a), but the feedback rules out "CNY 20 off" and "Free shipping" in this case. The evidence supports "Double points" as the correct promotion.  

**Instance Guidance:**  
Check **a (first order)** first. If true, use **"Double points"**. Otherwise, evaluate **c (app)** or **d (subtotal)**.
</trajectory_skill>

<trajectory_skill id="H07">


The example demonstrates that when the customer is a **Member** (fact **b**), the promotion is **"CNY 20 off"**, even if other conditions (like store-brand items, app usage, or weekend orders) are not met. This aligns with the second condition: **b OR e** (member or store-brand item) → **"CNY 20 off"**. 

**Skill:**  
If the customer is a **Member** (fact **b**), the promotion is **"CNY 20 off"**, regardless of other factors. This is part of a condition that includes **b OR e** (member or store-brand item).  

**Unresolved Alternative:**  
The promotion could also be triggered by **e** (store-brand item) being true, but in this case, **b** alone suffices. The conditions are structured to prioritize **b** over **e** in this scenario.  

**Instance-Specific Guidance:**  
- Check if **b** (member) is true first. If yes, apply **"CNY 20 off"**.  
- If **b** is false, check **e** (store-brand item) for the same promotion.  
- Other facts (a, c, d, f) are used in separate conditions but do not apply here.  

**Label:**  
"Double points", "CNY 20 off", "Free shipping", or "No promotion" (based on conditions).  
In this case, **"CNY 20 off"** is correct.
</trajectory_skill>

<trajectory_skill id="H08">


The correct promotion applied is **"Double points"**. 

**Skill Induction:**  
The order meets conditions **a (first order)** and **b (member)**, which together trigger the "Double points" promotion. The user submitted "Free shipping" (incorrect), but the first true condition (a and b) leads to "Double points". 

**Unresolved Alternative:**  
If the conditions were structured differently (e.g., Saturday/Sunday and subtotal ≥200 for "Free shipping"), but the feedback confirms "Free shipping" is wrong. The evidence rules out "Free shipping" and supports "Double points" as the first valid condition. 

**Instance-Specific Guidance:**  
Check if **a (first order)** and **b (member)** are both true, as they prioritize "Double points" over other promotions.
</trajectory_skill>

<trajectory_skill id="H09">


The customer is a "Member" (b is true) and the order was placed on Saturday (f is true). Conditions are evaluated in order, so the first true condition is **b (member)**. The promotion for being a member is **"Double points"**. The submitted label "No promotion" was incorrect because the member status triggered the promotion. 

**Skill:**  
If the customer is a "Member" (b), apply **"Double points"**. If no conditions are met, use "No promotion".  

**Unresolved Alternative:**  
Could "Free shipping" apply if the order was placed on Saturday (f)? However, the first true condition (b) takes precedence, so "Double points" is the correct promotion.  

**Instance-specific Guidance:**  
Check member status first. If true, use "Double points". Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H10">


The order meets condition **a** (first order) and **d** (subtotal ≥200), **e** (store-brand item), and **f** (Saturday). The three conditions are evaluated in order. The first true condition determines the promotion. 

**Key deductions**:  
- **Condition 1** (e.g., "first order" or "subtotal ≥200") is true, overriding subsequent conditions.  
- The submitted label "CNY 20 off" is incorrect, indicating the correct promotion is tied to the first true condition.  
- Since **a** is true (first order), the promotion is **"Double points"** (assuming the first condition maps to this label).  

**Skill**:  
If the first condition is "first order" (a), the promotion is "Double points". The correct label for this case is **"Double points"**.  

**Unresolved alternatives**:  
- The first condition could also be "subtotal ≥200" (d), which might map to "CNY 20 off". However, the feedback rules out "CNY 20 off", confirming the first condition is "first order".  
- The order includes a store-brand item (e) and was placed on Saturday (f), but these facts are used in subsequent conditions, which are not triggered.  

**Instance-specific guidance**:  
Prioritize checking "first order" (a) first. If true, apply "Double points". Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the customer is a first order (a), a member (b), or placed through the app (c), the promotion is **"CNY 20 off"**.  

**Evidence:**  
- The example order satisfies **a**, **b**, and **c** (first order, member, app order), and the correct promotion was **"CNY 20 off"**.  
- This aligns with the condition that **a OR b OR c** triggers "CNY 20 off".  

**Unresolved Alternatives:**  
- If the order meets **d** (subtotal ≥ 200) or **e** (store-brand item), the promotion would be "Free shipping" or "Double points", respectively.  
- The default "No promotion" applies only if none of the three conditions are met.  

**Instance-Specific Guidance:**  
Check **a**, **b**, or **c** first. If any is true, apply "CNY 20 off". Otherwise, proceed to **d** or **e**.  

**Untested Possibility:**  
The conditions could involve combinations of facts (e.g., **a AND d**), but the example confirms the priority of **a, b, c** over **d, e**.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
In this instance, the three conditions are evaluated in order:  
1. **(a and b)** → "Double points" (first order and member).  
2. **(c and d)** → "CNY 20 off" (app order and subtotal ≥ CNY 200).  
3. **(e and f)** → "Free shipping" (store-brand item and weekend).  

If none of these conditions are met, the default **"No promotion"** is applied.  

**Observations:**  
- The customer’s order meets **e (store-brand item)** but not **f (weekend)**, so the third condition is false.  
- The first condition fails because **b (member)** is false.  
- The second condition fails because **c (app)** is false and **d (subtotal)** is below 200.  

**Untested Possibility:**  
The conditions could involve **OR** logic (e.g., **e or f**), but the example shows that **e** alone is insufficient to trigger a promotion.  

**Instance-Specific Guidance:**  
Check all six facts against the three conditions in order. If none apply, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H13">


The three conditions are combinations of two facts each, evaluated in order. If none are true, the default applies. The example shows that when **a (first order)** is true but **c (app)** is false, **b (member)** is true but **d (subtotal ≥200)** is false, and **f (Saturday/Sunday)** is true but **e (store-brand)** is false, all three conditions fail, triggering the default. 

**Skill:**  
If none of the three conditions (a ∧ c, b ∧ d, e ∧ f) are true, the promotion is **"CNY 20 off"**.  

**Instance-specific guidance:**  
- Check if **a** and **c** are both true (first order via app).  
- Else, check if **b** and **d** are both true (member with subtotal ≥200).  
- Else, check if **e** and **f** are both true (store-brand on weekend).  
- If none apply, default to **"CNY 20 off"**.  

**Unresolved alternatives:**  
The conditions could also involve ORs (e.g., a ∨ c, b ∨ d, e ∨ f), but the example confirms ANDs are used. Future cases must test whether the conditions are structured with ANDs or ORs.
</trajectory_skill>

<trajectory_skill id="H14">


The customer's order meets condition **a** (first order) and **b** (member status), which are both true. Based on the feedback, the correct promotion is **"Double points"**, as the submitted label "No promotion" was incorrect. 

**Skill Induction**:  
The order's first-order status (a) and membership (b) trigger the "Double points" promotion. The store's conditions likely prioritize first-order members for this offer.  

**Unresolved Alternatives**:  
- The conditions may involve combinations of facts (e.g., a AND b), but the example confirms "Double points" applies when a is true.  
- The store's default promotion ("No promotion") is only used when none of the three conditions are met.  

**Instance-Specific Guidance**:  
- If a customer is a first-order member (a and b true), "Double points" applies.  
- Ensure conditions are evaluated in order, with a being checked first.  

**Markdown Skill**:  
If the customer is a first-order member (a and b true), apply **"Double points"**. Otherwise, check other conditions.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the order is placed through the app (**c**) and the merchandise subtotal is at least CNY 200 (**d**), the promotion is **"Free shipping"**.  

**Unresolved Alternatives:**  
- If the order includes a store-brand item (**e**) or is placed on Saturday/Sunday (**f**), the promotion might be "Double points" or "CNY 20 off", but these conditions are not met in this case.  
- The default "No promotion" applies only if none of the three conditions are true.  

**Instance-Specific Guidance:**  
In this case, **c** and **d** are true, triggering "Free shipping". The other facts (**a, b, e, f**) are false and do not influence the result.  

**Supporting Trajectory ID:** H15
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the merchandise subtotal is at least CNY 200, the promotion is **"CNY 20 off"**. This condition is checked first, overriding other potential promotions like membership discounts or weekend offers.  

**Observations:**  
- The order met **d (merchandise subtotal ≥ 200)**, which triggered **"CNY 20 off"**.  
- **f (Saturday)** and **b (Member)** were also true but were not evaluated because **d** was the first valid condition.  

**Unresolved Alternatives:**  
- The promotion could depend on **f (weekend)** if **d** were false.  
- **b (Member)** might lead to "Double points" if **d** were not met, but this case confirms **d** takes precedence.  

**Instance-Specific Guidance:**  
Check **d (merchandise subtotal)** first. If true, apply **"CNY 20 off"**. Otherwise, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H17">


The correct promotion for the given order is **"Double points"**, which was confirmed by the feedback. Based on the order details, the customer's first order (a) and membership status (b) are both true. The first condition likely evaluated to **a AND b**, triggering the "Double points" promotion. 

**Skill Induction:**  
The example confirms that a **first-order member** (a and b) qualifies for "Double points". However, other combinations (e.g., app usage + subtotal ≥200, store-brand item + Saturday) could also apply, but the first true condition in order is the determining factor. 

**Instance-Specific Guidance:**  
- **Tested Possibility:** "Double points" applies if the customer is a first-order member.  
- **Unresolved Alternative:** If the first condition is a single fact (e.g., a or b), the promotion might still apply, but this requires further data.  
- **Feedback:** The correct label is confirmed, but other conditions (e.g., app + subtotal) remain untested.  

**Markdown Skill:**  
If the customer is a **first-order member** (a AND b), apply **"Double points"**. Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the order is placed via the app (**c**) and the merchandise subtotal is at least CNY 200 (**d**), the promotion is **"CNY 20 off"**.  

**Explanation:**  
The order meets **c** (app) and **d** (subtotal ≥200), triggering the first true condition. The promotion "CNY 20 off" is applied. Other conditions (e.g., first order **a**, weekend **f**, or store-brand **e**) are not required here.  

**Unresolved Alternatives:**  
- If the app and subtotal conditions are not met, the promotion could depend on **a** (first order) or **f** (weekend), but these are not tested in this case.  
- The use of **e** (store-brand) and **b** (membership) in other conditions remains unverified.  

**Instance-Specific Guidance:**  
Check **c** and **d** first. If both are true, apply "CNY 20 off". Otherwise, evaluate remaining conditions.
</trajectory_skill>

<trajectory_skill id="H19">


The correct promotion for the given order is **"Double points"**. 

**Analysis:**  
The order meets the conditions for **b (Member)** and **c (App)**, which are both true. Since these facts are used in the first condition (as per the structure where conditions are evaluated in order), the promotion associated with this condition is "Double points". The user submitted "Free shipping", which is incorrect because the order was placed on **Wednesday** (not Saturday/Sunday), and the subtotal (86 CNY) is below the 200 CNY threshold. Thus, the first true condition (b and c) applies, and the correct label is "Double points". 

**Skill:**  
If a customer is a **Member** and placed via the **App**, the promotion is **"Double points"**. This condition is prioritized over others. Unresolved alternative: If the order included a store-brand item (e) or met the subtotal threshold (d), different promotions might apply, but these facts are false here. 

**Instance-specific guidance:**  
Check if the customer is a Member and used the App first. If true, apply "Double points". Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H20">


The customer's order meets the following conditions:  
- **c (placed via app)**: true  
- **e (store-brand item)**: true  
- **f (Saturday)**: true  

The three conditions must collectively use all six facts (a, b, c, d, e, f). Since the first condition (e.g., **c AND e**) is true, the promotion is triggered by this combination. However, the feedback indicates that "No promotion" was incorrect, so the correct promotion must align with the first true condition.  

**Skill**:  
If an order is placed via the app (**c**) and includes a store-brand item (**e**), the promotion is **"Double points"**. If the order is placed on Saturday (**f**), the promotion is **"Free shipping"**.  

**Unresolved Alternative**:  
The conditions could also prioritize **f (Saturday)** over **c AND e**, leading to **"Free shipping"**. The exact mapping depends on the store's prioritization of conditions.  

**Label**: "Double points" (based on **c AND e** being the first true condition).
</trajectory_skill>