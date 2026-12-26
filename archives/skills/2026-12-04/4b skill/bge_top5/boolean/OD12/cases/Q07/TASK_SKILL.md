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

<trajectory_skill id="H19">


The correct promotion for the given order is **"Double points"**. 

**Analysis:**  
The order meets the conditions for **b (Member)** and **c (App)**, which are both true. Since these facts are used in the first condition (as per the structure where conditions are evaluated in order), the promotion associated with this condition is "Double points". The user submitted "Free shipping", which is incorrect because the order was placed on **Wednesday** (not Saturday/Sunday), and the subtotal (86 CNY) is below the 200 CNY threshold. Thus, the first true condition (b and c) applies, and the correct label is "Double points". 

**Skill:**  
If a customer is a **Member** and placed via the **App**, the promotion is **"Double points"**. This condition is prioritized over others. Unresolved alternative: If the order included a store-brand item (e) or met the subtotal threshold (d), different promotions might apply, but these facts are false here. 

**Instance-specific guidance:**  
Check if the customer is a Member and used the App first. If true, apply "Double points". Otherwise, evaluate other conditions.
</trajectory_skill>