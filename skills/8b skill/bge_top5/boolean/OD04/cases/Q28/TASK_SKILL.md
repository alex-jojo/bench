<trajectory_skill id="H02">


**Skill:**  
In this instance, the promotion "CNY 20 off" is applied when the merchandise subtotal is at least CNY 200 (fact **d**) and this condition is evaluated before other potential conditions (e.g., first order **a** or membership **b**). The order meets **d** (subtotal 218 ≥ 200) and **a** (first order), but since **d** is checked first, it triggers the promotion. This establishes that **d** is prioritized over **a** in the condition order.  

**Unresolved Alternative:**  
It remains possible that other conditions (e.g., **c** or **e**) could also trigger promotions, but the evidence here confirms **d** is the first true condition. The exact evaluation order of conditions is not fully determined by this single observation.  

**Guidance:**  
When evaluating promotions, prioritize **d** (subtotal ≥ 200) over **a** (first order) and **b** (membership status) in the condition sequence. Verify if **d** is the first true condition to apply "CNY 20 off."
</trajectory_skill>

<trajectory_skill id="H10">


- **Observations**: The order was placed via the app (c = true), includes a store-brand item (e = true), and on Saturday (f = true). The three conditions for this instance are likely ordered as **c → e → f**. Since **c** is true first, the promotion is determined by this condition.  
- **Untested Possibility**: The promotion for app usage (c) could be "Double points" or "Free shipping," but the feedback rules out "No promotion," confirming at least one condition applies.  
- **Skill**: If the app (c) is the first true condition, the promotion is **"Free shipping"** (assuming c maps to this label). However, without explicit mapping, "Double points" or "CNY 20 off" remain unresolved alternatives.  
- **Guidance**: Prioritize conditions with clear, unique triggers (e.g., app usage) over ambiguous ones (e.g., store-brand items). Resolve conflicts by testing condition order and promotion mappings in future cases.  
- **Unresolved**: The exact promotion for condition c is unclear; further data is needed to confirm "Free shipping" vs. other options.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When a customer has no prior orders (a) and is a member (b), the promotion is **"Double points"**, regardless of other conditions. This overrides any potential promotions tied to store-brand items (e) or weekend orders (f).  

**Unresolved Alternative:**  
If the first condition (a AND b) were false, the second condition (e OR f) might trigger "CNY 20 off," but this is not the case here.  

**Instance Guidance:**  
In this case, the order qualifies for "Double points" due to being a first order (a) and a member (b). The store-brand item (e) and Saturday (f) are irrelevant here because the first condition is met.  

**Trajectory ID:** H12
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the order was placed on Saturday (fact **f**) and it is the first true condition among the evaluated criteria, the promotion is **"Double points"**. This is supported by observation **H19**, where **f** (Saturday) was true and triggered the label. However, other combinations (e.g., **d** or **e** being first) remain untested.  

**Guidance:**  
- Prioritize checking **f** (Saturday/Sunday) early in the condition order, as it directly maps to "Double points" in this case.  
- Unresolved: If **d** (subtotal ≥200) or **e** (store-brand) are evaluated first, their promotions ("CNY 20 off" or "Free shipping") might apply.  
- Example **H19** confirms **f** → "Double points" but does not rule out other condition orders.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:** If the order is placed on a weekend (Saturday/Sunday) and the customer used the app, the promotion is "Free shipping."  

**Observations:**  
- Fact **f** (Saturday) is true, and **c** (app) is true in the example. The correct label "Free shipping" aligns with **f** being the first true condition.  
- The presence of **e** (store-brand item) and **a** (first order) does not override this rule.  
- The default "No promotion" applies only if **f**, **e**, and **c** are false.  

**Unresolved Alternatives:**  
- Could **f** and **e** together trigger "Free shipping" in other cases, but the example confirms **f** alone suffices.  
- The order of conditions (e.g., **f** before **e**) ensures **f** takes precedence, even if **e** is also true.  

**Guidance:** Prioritize weekend placement (**f**) and app usage (**c**) as primary triggers for "Free shipping" in this instance.
</trajectory_skill>