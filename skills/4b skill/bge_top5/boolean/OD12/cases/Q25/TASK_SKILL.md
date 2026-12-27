<trajectory_skill id="H04">


**Skill Induction:**  
The example shows that when the merchandise subtotal is at least CNY 200 (condition **d**), the promotion is **"CNY 20 off"**. However, this only applies if **d** is evaluated before other conditions (like **a** or **b**). The customer's first-order status (**a**) and membership (**b**) are not the first conditions checked here, as the promotion was triggered by **d**. This suggests that **d** is prioritized over **a** and **b** in this instance.  

**Untested Possibility:**  
If the three conditions were ordered differently (e.g., **a** first), the promotion might have been **"Double points"**. However, the example confirms that **d** was the first true condition.  

**Instance-Specific Guidance:**  
- **d** (merchandise subtotal ≥ CNY 200) directly triggers **"CNY 20 off"** in this case.  
- **a** (first order) and **b** (membership) are not the first conditions checked here, so their promotions (e.g., **"Double points"**) are not applicable.  
- **e** (store-brand item) and **f** (Saturday/Sunday) are false, so they do not influence the result.  

**Unresolved Alternative:**  
The order channel (**c**) is "Website," which is not the app, but the promotion was still applied based on **d**. This implies that **c** is not a condition in this instance’s three conditions.  

**Markdown Skill:**  
If the merchandise subtotal is at least CNY 200 (**d**), apply **"CNY 20 off"**. If **d** is false, check other conditions in order; otherwise, default to **"No promotion"**.
</trajectory_skill>

<trajectory_skill id="H05">


The order has a membership status of "Member" (b), was placed via the app (c), includes a store-brand item (e), and was placed on Saturday (f). The three conditions are evaluated in order:  
1. **b and c** (Member + App) → **CNY 20 off** (applies, as both facts are true).  
2. **e and f** (Store-brand + Saturday) → **Free shipping** (not checked, since condition 1 is true).  
3. **d** (subtotal ≥ 200) → **No promotion** (not applicable).  

The feedback confirms the submitted label "No promotion" is incorrect, ruling out the default. The correct promotion is **CNY 20 off**, as condition 2 (b and c) is the first true condition.  

**Skill**: If the customer is a "Member" and placed the order via the app, apply **CNY 20 off**.  
**Unresolved alternative**: Could the promotion be "Free shipping" if e and f are true? (Not tested in this case).  
**Instance-specific guidance**: Check "Member + App" first; if true, apply "CNY 20 off".
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the three conditions (1) **a (first order) AND c (app)**, (2) **d (subtotal ≥ CNY 200) AND e (store-brand item)**, and (3) **f (Saturday/Sunday) OR b (member)** are all false, the promotion is **"No promotion"**.  

**Instance-specific guidance:**  
- In this case, **a (first order)** is true, but **c (app)** is false (order placed via Website), so the first condition fails.  
- **d (subtotal ≥ CNY 200)** is false (subtotal = CNY 86), and **e (store-brand item)** is true, so the second condition fails.  
- **f (Saturday/Sunday)** and **b (member)** are both false, so the third condition fails.  
- All conditions are false, leading to the default **"No promotion"**.  

**Unresolved alternatives:**  
- The conditions could be structured differently (e.g., using other combinations of facts), but the example confirms that the default applies when **a, d, f, b** are false and **c, e** are mixed.  
- No further evidence is available to confirm or rule out alternative condition mappings.
</trajectory_skill>

<trajectory_skill id="H16">


The example's correct promotion is "CNY 20 off", which aligns with the second condition being true. The three conditions are evaluated in order, and the first true condition determines the promotion. In this case:

1. **Condition 1** (a = first order) is **false** (prior orders = 2).  
2. **Condition 2** (d = subtotal ≥ CNY 200) is **true** (subtotal = 218).  
3. **Condition 3** (f = Saturday/Sunday) is **true** (order day = Saturday), but it is **not evaluated** because Condition 2 already applies.  

The three conditions use **a, d, f** (three facts), but the problem states that all six facts must be used once. This discrepancy suggests the conditions may involve combinations of facts. However, based on the example, the promotion is triggered by the **subtotal over 200** (d), making "CNY 20 off" the correct label.  

**Skill:**  
If the **merchandise subtotal is ≥ CNY 200**, apply **"CNY 20 off"**.  

**Unresolved Alternative:**  
The three conditions might involve combinations of facts (e.g., membership AND subtotal), but the example confirms "CNY 20 off" is correct when subtotal is ≥ 200. The other facts (b, c, e) may not directly influence this case, leaving their roles untested.  

**Instance-specific guidance:**  
Check the **subtotal** first. If ≥ CNY 200, apply "CNY 20 off". For other cases, evaluate remaining conditions.
</trajectory_skill>

<trajectory_skill id="H19">


The instance has a customer with 2 prior orders (a: false), membership status "Member" (b: true), app order (c: true), subtotal 86 CNY (d: false), third-party brands (e: false), and Wednesday order (f: false). 

**Conditions Evaluation:**
- **Condition 1:** "b and c" (Member and app) → **True** (both facts are true). This would trigger the promotion associated with this condition. 
- **Condition 2:** "d or e" (subtotal ≥200 or store-brand) → False. 
- **Condition 3:** "f" (Saturday/Sunday) → False. 

**Label Inference:** The first true condition is "b and c", which maps to **"Double points"** (as "Free shipping" is not applicable here). The user submitted "Free shipping", which is incorrect because the conditions do not meet the criteria for that label. 

**Skill:**  
If a customer is a "Member" and placed the order via the app, the promotion is **"Double points"**.  
**Unresolved Alternative:** The conditions for "CNY 20 off" or "Free shipping" are not met in this case, but their applicability depends on other untested fact combinations.  

**Instance-Specific Guidance:**  
- "Double points" applies when both membership and app usage are true.  
- "Free shipping" requires either Saturday/Sunday (f) or a higher subtotal (d).  
- "CNY 20 off" might apply if store-brand items (e) were included, but this case does not meet that.
</trajectory_skill>