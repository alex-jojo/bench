<trajectory_skill id="H01">


**Skill:**  
If the customer is a member (fact b) and placed the order through the app (fact c), the promotion is "Double points".  

**Observations:**  
- For H01, facts b (membership) and c (app) are both true, satisfying the first condition. This directly maps to "Double points", confirmed by correct feedback.  
- Fact e (store-brand item) and f (Saturday) are also true but are not tested in this case, leaving their role in other conditions unresolved.  
- Fact d (subtotal ≥200) is false, ruling out "Free shipping" (which might depend on d or f) and "CNY 20 off" (which could tie to e).  

**Unresolved Alternatives:**  
- The order day (f) could trigger "Free shipping" if it were the first true condition, but this is not tested here.  
- The store-brand item (e) might link to a different promotion, but its condition order is unconfirmed.  

**Guidance:**  
Prioritize conditions involving membership (b) and app usage (c) for "Double points". Verify other conditions (e, f) in separate cases.
</trajectory_skill>

<trajectory_skill id="H02">


- **Observations**: 
  - The order was placed on **Saturday** (fact **f** is true). 
  - Membership status is **Member** (fact **b** is true), but this does not override **f** if **f** is evaluated first. 
  - The merchandise subtotal is **CNY 86** (fact **d** is false), and no store-brand items are present (fact **e** is false). 
  - The order was placed via **Website** (fact **c** is false). 

- **Skill**: 
  If the order is placed on **Saturday or Sunday** (fact **f**) and no higher-priority condition (e.g., **a**, **b**, **c**, **d**, **e**) is true, the promotion is **Free shipping**. 

- **Unresolved**: 
  The example confirms **f** triggers **Free shipping**, but the order of conditions (e.g., whether **f** is prioritized over **b**) remains untested. Other scenarios (e.g., **b** being true and **f** being false) could yield different outcomes. 

- **Guidance**: 
  Prioritize **f** (weekend orders) as a key trigger for **Free shipping**, but verify if other conditions (e.g., **b**) might override it in different contexts.
</trajectory_skill>

<trajectory_skill id="H03">


The observations establish that in the instance H03, none of the three conditions were met. This is because the three conditions likely involve combinations of the facts that are false in this case (e.g., app usage `c` and weekend `f`). While the facts `a`, `b`, `d`, and `e` are true, the conditions were structured to exclude these, leading to the default "No promotion". 

**Skill for Future Cases:**  
If an order meets **none of the three conditions** (e.g., no app usage, not a member, subtotal <200, no store-brand items, or not on weekends), the default promotion "No promotion" applies. Unresolved: The exact conditions are not fully specified, but the evidence rules out any promotion being triggered in this case.  

**Instance-Specific Guidance:**  
- Prior orders `a` and membership `b` are true, but they do not trigger a promotion if the conditions are structured to prioritize other factors (e.g., app usage or weekend orders).  
- The presence of store-brand items `e` and subtotal `d` does not override the default if the conditions are not met.  
- The default "No promotion" is valid when all three conditions are false, even if some facts (like `a`, `b`, `d`, `e`) are true.  

**Unresolved Alternative:**  
The conditions might involve complex combinations (e.g., `a AND c`, `b AND d`, `e AND f`), but the evidence confirms that none were satisfied here.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:** When a customer has a first order (a) and is a member (b), the promotion is "CNY 20 off".  
**Observations:** The example order satisfies both a (first order) and b (member), triggering the "CNY 20 off" promotion despite the subtotal being below CNY 200. This rules out the subtotal (d) and store-brand (e) conditions for this instance.  
**Unresolved Alternative:** The promotion might also apply to non-members under other conditions, but this example does not confirm or deny that.  
**Guidance:** Prioritize checking a and b first. If both are true, apply "CNY 20 off" regardless of other factors.
</trajectory_skill>

<trajectory_skill id="H20">


The example order has a merchandise subtotal of CNY 218 (d = true), includes a store-brand item (e = true), and was placed on Saturday (f = true). However, the submitted label "Free shipping" was incorrect. This implies that the promotion applied is not tied to e or f. Since d is true and the conditions are evaluated in order, the promotion is determined by the first true condition. If the first condition is d (subtotal ≥ 200), the promotion would be "CNY 20 off." The feedback rules out "Free shipping," confirming that the correct promotion is "CNY 20 off." 

**Skill**: When the merchandise subtotal is ≥ CNY 200 (d = true) and no earlier condition is met, the promotion is "CNY 20 off." The presence of e or f does not override this if d is the first true condition. Unresolved: The exact order of conditions is unknown, but d being true and the incorrect submission of "Free shipping" supports this conclusion.
</trajectory_skill>