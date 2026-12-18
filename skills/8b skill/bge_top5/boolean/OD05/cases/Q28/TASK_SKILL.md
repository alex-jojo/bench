<trajectory_skill id="H03">


**Skill:**  
When a customer is a member (b) and the merchandise subtotal is ≥200 (d), the promotion "CNY 20 off" applies.  

**Observations:**  
- The order meets **b** (membership) and **d** (subtotal ≥200), triggering the first true condition.  
- **e** (store-brand item) and **f** (weekend) are false, so they do not override.  
- The default ("No promotion") is irrelevant here.  

**Unresolved Alternative:**  
If the first condition had checked **e** (store-brand item) instead of **b** and **d**, the outcome might differ. However, the feedback confirms "CNY 20 off" is correct, so this alternative is ruled out for this instance.  

**Guidance:**  
Prioritize checking membership status and subtotal thresholds first. Store-brand items or weekend orders may not override these conditions unless explicitly structured in the rules.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the order was placed on a Saturday or Sunday (fact f), the promotion applied is **Free shipping**. This is supported by observation H05, where the order day was Saturday, and the correct label was "Free shipping".  

**Unresolved Alternatives:**  
- If the conditions were ordered differently (e.g., checking subtotal or membership first), other promotions might apply. However, the feedback confirms "Free shipping" as correct, ruling out alternative labels for this instance.  
- The presence of a member (fact b) and no prior orders (fact a) could interact with other conditions, but the example’s feedback confirms the priority of fact f.  

**Guidance:**  
In cases where the order day is Saturday or Sunday, prioritize "Free shipping" as the promotion unless another condition (e.g., subtotal ≥200 or membership status) is explicitly checked first in the condition hierarchy.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When the order is placed through the app (fact c) and the merchandise subtotal is at least CNY 200 (fact d), the promotion "CNY 20 off" is applied. This is supported by the example where both conditions c and d were true, and the promotion was correctly labeled as "CNY 20 off."  

**Observations:**  
- The order met facts c (app) and d (subtotal ≥200), which triggered the first true condition in the evaluation order.  
- Facts e (store-brand) and f (Saturday) were not used in the first true condition, so they do not override the result in this case.  

**Unresolved Alternatives:**  
- If the conditions were ordered differently (e.g., checking fact e or f first), the outcome might vary. However, the example confirms that the current structure prioritizes c and d for this promotion.  
- The role of membership status (fact b) and prior orders (fact a) remains untested in this instance, as they were not part of the first true condition.  

**Guidance:**  
In future cases, prioritize checking app usage (c) and subtotal threshold (d) as primary conditions for "CNY 20 off." Verify the evaluation order of conditions to ensure consistency with the observed outcome.
</trajectory_skill>

<trajectory_skill id="H15">


The observations establish that the customer's first order (a), is a member (b), placed via the app (c), has a subtotal ≥200 (d), and was placed on Saturday (f). Fact e (store-brand item) is false. The three conditions and default must map to the labels. Since the submitted label "CNY 20 off" is incorrect, the correct promotion must be determined by the first true condition. 

If the first condition is **(a AND b)**, it is true, triggering **Double points**. This aligns with the feedback, as the user's submission was wrong. Alternatively, if the first condition is **(c AND d)**, it would also be true, leading to **Free shipping**, but this contradicts the feedback. Thus, the most plausible scenario is that **(a AND b)** is the first condition, mapping to **Double points**. 

**Skill:** When a customer is a member (b) and places their first order (a), the promotion is **Double points**, overriding other conditions. The user's submission of "CNY 20 off" was incorrect, likely due to misassociating Saturday (f) with the promotion. Unresolved: If the first condition is **(c AND d)**, the correct label could be **Free shipping**, but this is ruled out by the feedback. 

**Instance-specific guidance:** Prioritize conditions involving membership (b) and first order (a) as they are more likely to trigger promotions. Unresolved: The exact condition order remains ambiguous without explicit rules.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
In this instance, if the three conditions (which include facts a, b, c, d, or f) are all false, the default "No promotion" is applied. The example confirms this when the customer has prior orders (a false), is a regular member (b false), ordered via the website (c false), subtotal < CNY 200 (d false), and ordered on a weekday (f false). The presence of a store-brand item (e true) does not trigger a promotion here, indicating the three conditions did not include e.  

**Unresolved Alternative:**  
If the three conditions included e (store-brand item) but were structured with additional constraints (e.g., combined with other facts), it might have triggered a promotion. However, the correct feedback rules out this possibility for this instance.  

**Guidance:**  
When evaluating promotions, prioritize conditions that align with the customer's order details (e.g., app usage, subtotal, day of week). If all conditions fail, default to "No promotion." Always verify whether the three conditions include the relevant facts (e.g., e) to avoid misclassification.
</trajectory_skill>