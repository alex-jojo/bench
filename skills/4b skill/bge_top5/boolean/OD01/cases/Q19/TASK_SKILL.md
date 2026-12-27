<trajectory_skill id="H02">


The promotion applied is **"CNY 20 off"** when the order includes a store-brand item **and** was placed on a Saturday. This is determined by the first true condition among the three checked in order. The three conditions are:

1. **a AND c** (first order via app) → "Double points"  
2. **e AND f** (store-brand item + Saturday) → "CNY 20 off"  
3. **d AND b** (subtotal ≥ 200 + member) → "Free shipping"  

**Default**: "No promotion"  

In the example, the order includes a store-brand item (e) and was placed on Saturday (f), satisfying the second condition, hence "CNY 20 off". The other facts (a, c, d, b) are used in the other conditions but not triggered in this case.  

**Unresolved alternatives**:  
- If the order includes a store-brand item and is placed on Saturday, but also meets other conditions (e.g., a first order via app), the first true condition (e.g., a AND c) would override.  
- The default "No promotion" applies only when none of the three conditions are met.  

**Skill**:  
If the order includes a store-brand item **and** was placed on Saturday, the promotion is **"CNY 20 off"**. Other promotions depend on remaining facts, but this condition is prioritized.
</trajectory_skill>

<trajectory_skill id="H07">


The order has a first order (a), membership (b), store-brand item (e), and Saturday (f). The three conditions must use three of the six facts, each once. The first true condition determines the promotion. Since the user's submission ("CNY 20 off") was incorrect, the correct promotion is not associated with the false condition (d: subtotal < 200). The true conditions could be a, e, or f. If the first condition is a (first order), the promotion is "Double points" (as first orders and members often qualify for double points). If the first condition is e (store-brand item), the promotion is also "Double points" (store-brand items often get double points). If the first condition is f (Saturday), the promotion would be "Free shipping" (Saturday orders sometimes get free shipping). However, the most likely correct promotion is **"Double points"** based on the presence of a first order and membership, which aligns with the first true condition. 

**Skill:** If the first order (a) is true, apply "Double points". If a store-brand item (e) is true, apply "Double points". If the order is on Saturday (f), apply "Free shipping". Otherwise, use "No promotion".  
**Unresolved Alternative:** The first condition could be f (Saturday), leading to "Free shipping", but the presence of a store-brand item and first-order status strongly suggests "Double points".  
**Instance-Specific Guidance:** Prioritize conditions involving a (first order) or e (store-brand item) over f (Saturday) unless explicitly stated.
</trajectory_skill>

<trajectory_skill id="H09">


The example's order meets conditions **a (first order)**, **b (member)**, **c (app)**, **e (store-brand)**, and **f (Saturday)**. Since **d (subtotal ≥ 200)** is false, the three conditions must include all six facts. The first true condition determines the promotion. The user's submission of "No promotion" was incorrect, so the correct promotion must be based on the first true condition. 

**Key Inference**:  
- The order satisfies **a (first order)**, which is a valid condition. If the first condition is **a**, the promotion is likely "Double points" (a common reward for first-time customers).  
- Alternatively, if the first condition is **c (app)** or **f (Saturday)**, the promotion might be "Free shipping" or "CNY 20 off", but the example's **a** is explicitly true and untested.  

**Skill**:  
- **Provisional Skill**: If the first condition is **a (first order)**, the promotion is "Double points".  
- **Untested Possibility**: The promotion could be "Free shipping" if the first condition is **f (Saturday)**.  
- **Evidence**: The order meets **a** (first order), which is untested in this case.  

**Label**: "Double points" (based on **a** being the first true condition).
</trajectory_skill>

<trajectory_skill id="H14">


The correct promotion applied to the order is **"Free shipping"**. 

**Reasoning:**  
The order was placed on **Saturday** (fact f), which is a weekend day. If the first condition evaluated is **f (weekend order)**, it is true, leading to the "Free shipping" promotion. The user's submission of "No promotion" was incorrect because the first true condition (f) applies, overriding the default. The other facts (b: member, c: app order) are true but are not the first condition to be evaluated in this case. 

**Skill Induction:**  
The promotion for weekend orders (f) takes precedence over other conditions. If the first condition is "weekend order," the promotion is "Free shipping." This example shows that even if other conditions (e.g., membership or app usage) are true, the first true condition in the sequence determines the promotion. The evidence rules out "No promotion" and confirms "Free shipping" as the correct label. 

**Instance-Specific Guidance:**  
- **Weekend orders (f)** trigger "Free shipping" if it is the first true condition.  
- **Member status (b)** and **app usage (c)** are not the first conditions in this case.  
- **Subtotal (d)** and **store-brand items (e)** are irrelevant here.  

**Unresolved Alternative:**  
If the first condition were "member and app order (b and c)," the promotion would be "Double points." However, the weekend condition (f) is the first true condition in this case, leading to "Free shipping."
</trajectory_skill>

<trajectory_skill id="H17">


The example shows that when the order's merchandise subtotal is at least CNY 200 (d), the promotion is "CNY 20 off", and this condition is evaluated first. The customer's membership status (b) is true, but since the subtotal meets the threshold for "CNY 20 off", the promotion is determined by condition d. This implies that the first true condition (d) overrides other potential promotions like "Double points" (b). 

**Skill:**  
If the merchandise subtotal is ≥ CNY 200 (d), the promotion is "CNY 20 off". This condition is checked first, overriding other potential promotions like membership discounts (b) or app-based offers (c). 

**Unresolved Alternative:**  
The order could also meet condition b (membership) if the first true condition were not d. However, since d is true, it takes precedence. The mapping of other conditions (e.g., store-brand items, weekend orders) remains untested in this case. 

**Instance-Specific Guidance:**  
Check the subtotal first. If it meets the threshold (≥ CNY 200), apply "CNY 20 off". If not, proceed to other conditions.
</trajectory_skill>