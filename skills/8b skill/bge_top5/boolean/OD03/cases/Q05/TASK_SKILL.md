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

<trajectory_skill id="H04">


**Skill:** In this instance, the presence of facts `a` (first order), `c` (app), `d` (subtotal ≥200), `e` (store-brand item), and `f` (Saturday) rules out "Double points" as the promotion. The correct promotion must be among the remaining options (`CNY 20 off`, `Free shipping`, or `No promotion`). However, the specific condition triggering the correct promotion remains unresolved due to insufficient data. The evidence eliminates "Double points" but does not confirm the exact rule. 

**Guidance:** When multiple conditions (`a`, `c`, `d`, `e`, `f`) are true, prioritize evaluating conditions related to `e` (store-brand item) or `f` (Saturday) first, as they may override other promotions. Unresolved: Could the promotion depend on `d` (subtotal) or `c` (app) instead?
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
When the order is placed through the app (condition c) and it is the first true condition among the evaluated conditions, the promotion applied is "Free shipping". This is supported by observation H19, where the app channel (c) was true and triggered the promotion. However, other conditions (e.g., store-brand items or subtotal thresholds) could also influence the outcome if they appear earlier in the condition order. The evidence rules out "Double points" or "CNY 20 off" for this instance but does not confirm exclusivity of the app condition.  

**Guidance:**  
- Prioritize evaluating the app channel (c) early in the condition sequence to capture "Free shipping" promotions.  
- Unresolved: If conditions are reordered (e.g., store-brand item first), "CNY 20 off" might apply. Further observations are needed to confirm condition prioritization.
</trajectory_skill>

<trajectory_skill id="H20">


The example order has a merchandise subtotal of CNY 218 (d = true), includes a store-brand item (e = true), and was placed on Saturday (f = true). However, the submitted label "Free shipping" was incorrect. This implies that the promotion applied is not tied to e or f. Since d is true and the conditions are evaluated in order, the promotion is determined by the first true condition. If the first condition is d (subtotal ≥ 200), the promotion would be "CNY 20 off." The feedback rules out "Free shipping," confirming that the correct promotion is "CNY 20 off." 

**Skill**: When the merchandise subtotal is ≥ CNY 200 (d = true) and no earlier condition is met, the promotion is "CNY 20 off." The presence of e or f does not override this if d is the first true condition. Unresolved: The exact order of conditions is unknown, but d being true and the incorrect submission of "Free shipping" supports this conclusion.
</trajectory_skill>