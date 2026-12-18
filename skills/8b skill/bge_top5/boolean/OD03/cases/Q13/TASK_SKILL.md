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

<trajectory_skill id="H12">


**Skill:** When a customer has a first order (a) and is a member (b), the promotion is "CNY 20 off".  
**Observations:** The example order satisfies both a (first order) and b (member), triggering the "CNY 20 off" promotion despite the subtotal being below CNY 200. This rules out the subtotal (d) and store-brand (e) conditions for this instance.  
**Unresolved Alternative:** The promotion might also apply to non-members under other conditions, but this example does not confirm or deny that.  
**Guidance:** Prioritize checking a and b first. If both are true, apply "CNY 20 off" regardless of other factors.
</trajectory_skill>

<trajectory_skill id="H17">


The observations establish that the order satisfies **a** (first order), **d** (subtotal ≥ CNY 200), and **f** (Saturday). The three conditions and default are structured to evaluate these facts in order. Since **a** is true, the promotion is determined by **a**. However, the submitted label "Free shipping" was incorrect. The correct promotion for **a** (first order) is likely **"Double points"**, as it aligns with typical promotions for new customers. The evidence rules out "Free shipping" and "CNY 20 off" for this case. 

**Skill:**  
If a first-order (a) is true and no other condition overrides it, apply **"Double points"**. The presence of **d** and **f** does not override **a** unless conditions are ordered differently. Unresolved: If conditions are prioritized by **d** or **f**, "CNY 20 off" or "Free shipping" might apply, but current evidence supports **"Double points"**.
</trajectory_skill>

<trajectory_skill id="H20">


The example order has a merchandise subtotal of CNY 218 (d = true), includes a store-brand item (e = true), and was placed on Saturday (f = true). However, the submitted label "Free shipping" was incorrect. This implies that the promotion applied is not tied to e or f. Since d is true and the conditions are evaluated in order, the promotion is determined by the first true condition. If the first condition is d (subtotal ≥ 200), the promotion would be "CNY 20 off." The feedback rules out "Free shipping," confirming that the correct promotion is "CNY 20 off." 

**Skill**: When the merchandise subtotal is ≥ CNY 200 (d = true) and no earlier condition is met, the promotion is "CNY 20 off." The presence of e or f does not override this if d is the first true condition. Unresolved: The exact order of conditions is unknown, but d being true and the incorrect submission of "Free shipping" supports this conclusion.
</trajectory_skill>