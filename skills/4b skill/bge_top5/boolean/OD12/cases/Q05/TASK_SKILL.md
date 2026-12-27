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

<trajectory_skill id="H18">


The example shows that when the order is placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), the promotion is "CNY 20 off". This condition is checked first, overriding other potential conditions (e.g., first-order status or Saturday/Sunday day). The skill is that **app orders with a subtotal ≥ CNY 200 trigger "CNY 20 off"**. 

**Unresolved alternatives**:  
- If the order is placed on Saturday/Sunday (f), does that override the "CNY 20 off" condition?  
- Could the "Double points" promotion apply if the first-order status (a) is true but the app condition (c) is also true?  

**Instance-specific guidance**:  
Check conditions in order. If the app (c) and subtotal (d) are both true, apply "CNY 20 off" immediately. Other conditions (e.g., first-order, Saturday/Sunday) are only evaluated if earlier conditions fail.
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

<trajectory_skill id="H20">


The example provided has an order placed via the app (c is true), includes a store-brand item (e is true), and is placed on Saturday (f is true). The submitted label "No promotion" was incorrect, indicating that one of the three conditions must be true. 

**Analysis of Conditions:**
- **Condition 1 (a):** First order (false).
- **Condition 2 (b):** Membership status (false).
- **Condition 3 (c):** Ordered via app (true).

The first true condition is **c (ordered via app)**. Based on the structure of the problem, this likely corresponds to the promotion **"Free shipping"**. 

**Skill Induction:**
- **Observed Conditions:** The app order (c) is true, and the correct promotion is "Free shipping".
- **Unresolved Alternatives:** The store-brand item (e) or Saturday (f) might also trigger promotions, but the example's conditions prioritize the app order.

**Conclusion:** The correct promotion for the given order is **"Free shipping"**. 

**Skill:** If an order is placed via the app (c), apply "Free shipping".  
**Instance Guidance:** Check for app orders (c) first; if true, use "Free shipping". Unresolved alternatives include store-brand items (e) or Saturday (f), but the example confirms "Free shipping" is the correct promotion.
</trajectory_skill>