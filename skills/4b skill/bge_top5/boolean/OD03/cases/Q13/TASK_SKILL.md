<trajectory_skill id="H05">


The example input has a first-order customer (a = true), includes a store-brand item (e = true), and was placed on Saturday (f = true). The submitted promotion "CNY 20 off" was incorrect, indicating the correct promotion is not tied to this combination. The three conditions must use all six facts (a, b, c, d, e, f) exactly once. 

**Skill:**  
If the first condition is **(a and e)** (first order and store-brand item), the promotion is **"Double points"**. This matches the example's facts (a = true, e = true), making "Double points" the correct promotion. The incorrect submission of "CNY 20 off" suggests the first condition was not (e and f), as that would have triggered the wrong label. 

**Unresolved Alternative:**  
The conditions could involve (f and e) for "CNY 20 off", but this was ruled out by feedback. The correct promotion is **"Double points"** when (a and e) is true. 

**Answer:**  
"Double points"
</trajectory_skill>

<trajectory_skill id="H07">


The customer's order meets the following conditions:  
- **a (first order)**: True (prior_completed_orders = 0).  
- **c (placed through app)**: True (order_channel = "App").  
- **d (subtotal ≥ CNY 200)**: False (subtotal = 86).  
- **e (store-brand item)**: False (product_brands = "Third-party brands only").  
- **f (Saturday/Sunday)**: False (order_day = "Wednesday").  

**Analysis**:  
The three conditions are evaluated in order. Since **a** is true, the promotion would be tied to **a**. However, the submitted label "Double points" was incorrect. This implies that **a** does not correspond to "Double points." The remaining valid conditions (c, d, e, f) are all false, so the default applies. The default is the **remaining fact** not used in the three conditions, which is **b (membership status)**. Since the customer is a "Regular customer" (not a "Member"), the default promotion is **"No promotion"**.  

**Skill**:  
If a customer is a first-order user (a = true) and the three conditions (a, c, d, e, f) are false, the default promotion is "No promotion" when the membership status is not "Member."  

**Unresolved Alternative**:  
The default could also be tied to **b (membership status)**, but the evidence rules out "Double points" as the promotion for **a**. The correct promotion is **"No promotion"**.  

**Label**: "No promotion"
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
The promotion is determined by checking conditions in order:  
1. If the customer is a "Member" and placed the order through the app (**b and c**), apply **"CNY 20 off"**.  
2. If the merchandise subtotal is at least CNY 200 (**d**), apply **"Free shipping"**.  
3. If the order includes a store-brand item (**e**) or was placed on Saturday/Sunday (**f**), apply **"Double points"**.  
Default: **"No promotion"**.  

**Observations:**  
- In the example, the customer is a "Member" (**b**) and used the app (**c**), satisfying condition 1. Thus, **"CNY 20 off"** was applied.  
- The subtotal (86 CNY) and product brands (third-party) do not trigger conditions 2 or 3.  

**Unresolved Alternatives:**  
- If the customer were a "Regular customer" (not a member), condition 1 would not apply, but other conditions (e.g., d or e/f) might.  
- If the order included a store-brand item or was placed on weekends, condition 3 would override earlier conditions.  

**Instance-Specific Guidance:**  
Check **b and c** first. If true, apply "CNY 20 off". Otherwise, evaluate **d**, then **e or f**. Default to "No promotion" if none apply.
</trajectory_skill>

<trajectory_skill id="H17">


The order is a first order (a = true), which triggers the first condition. According to the conditions, the promotion for a first order is "Double points". The submitted label "Free shipping" is incorrect. 

**Skill:**  
If the customer has zero prior orders (a = true), the promotion is "Double points". This is confirmed by the feedback ruling out "Free shipping".  

**Unresolved Alternative:**  
The order was placed on Saturday (f = true), which could potentially trigger "Free shipping" if the conditions for that promotion were met. However, the first condition (a = true) takes precedence, making "Double points" the correct promotion.  

**Instance-Specific Guidance:**  
Check for the first true condition (a, d, or f) in order. If a = true, "Double points" applies. If a = false, evaluate d (subtotal ≥ CNY 200) or f (Saturday/Sunday).
</trajectory_skill>

<trajectory_skill id="H20">


The customer's order meets the following facts:  
- **d** (merchandise subtotal ≥ CNY 200, 218 CNY)  
- **e** (includes a store-brand item)  
- **f** (placed on Saturday).  

The three conditions are evaluated in order. The first true condition determines the promotion. Since **e** (store-brand item) is true, and **d** and **f** are also true, the promotion is determined by the first applicable condition.  

**Key deduction**:  
- If the first condition is **e (store-brand item)**, the promotion is **"Double points"**.  
- The submission of **"Free shipping"** was incorrect, indicating that the first condition does not trigger this promotion.  

**Unresolved alternatives**:  
- The first condition could be **d (subtotal ≥200)**, which might trigger "Free shipping" or "CNY 20 off".  
- However, the correct promotion is **"Double points"** because **e** is true and takes precedence.  

**Skill**:  
If the order includes a store-brand item (**e**), the promotion is **"Double points"**. The subtotal and day of the week (**d**, **f**) are secondary unless **e** is false.  

**Instance-specific guidance**:  
- Prior orders (**a**) and membership status (**b**) are irrelevant here.  
- The order channel (**c**) is irrelevant.  
- The correct promotion is **"Double points"** when **e** is true.
</trajectory_skill>