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

<trajectory_skill id="H15">


The observations establish that the order meets **c (placed via app)**, **d (subtotal ≥ CNY 200)**, and **f (Saturday)**. The conditions are ordered, and the first true condition determines the promotion. If the first condition is **(c AND d)**, it triggers **Double points**. If the first condition is **f**, it triggers **CNY 20 off**. Since the submitted label "No promotion" was incorrect, the correct promotion is either **Double points** or **CNY 20 off**, depending on the condition order. However, **c AND d** (app + subtotal) is a strong candidate for prioritization. The evidence rules out "No promotion" but does not confirm the exact condition order, leaving **Double points** as the most plausible answer. 

**Skill:** If an order satisfies both **c (app)** and **d (subtotal ≥ CNY 200)**, prioritize **Double points** over **CNY 20 off** or **Free shipping**. The default "No promotion" is invalid when any of the three conditions (a, c, d, f) are met. Unresolved: The exact condition order may vary, but **Double points** is the most likely correct label given the facts.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the order was placed on Saturday (fact **f**) and it is the first true condition among the evaluated criteria, the promotion is **"Double points"**. This is supported by observation **H19**, where **f** (Saturday) was true and triggered the label. However, other combinations (e.g., **d** or **e** being first) remain untested.  

**Guidance:**  
- Prioritize checking **f** (Saturday/Sunday) early in the condition order, as it directly maps to "Double points" in this case.  
- Unresolved: If **d** (subtotal ≥200) or **e** (store-brand) are evaluated first, their promotions ("CNY 20 off" or "Free shipping") might apply.  
- Example **H19** confirms **f** → "Double points" but does not rule out other condition orders.
</trajectory_skill>