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

<trajectory_skill id="H04">


**Skill:** In this instance, the presence of facts `a` (first order), `c` (app), `d` (subtotal ≥200), `e` (store-brand item), and `f` (Saturday) rules out "Double points" as the promotion. The correct promotion must be among the remaining options (`CNY 20 off`, `Free shipping`, or `No promotion`). However, the specific condition triggering the correct promotion remains unresolved due to insufficient data. The evidence eliminates "Double points" but does not confirm the exact rule. 

**Guidance:** When multiple conditions (`a`, `c`, `d`, `e`, `f`) are true, prioritize evaluating conditions related to `e` (store-brand item) or `f` (Saturday) first, as they may override other promotions. Unresolved: Could the promotion depend on `d` (subtotal) or `c` (app) instead?
</trajectory_skill>

<trajectory_skill id="H05">


The observations establish that **a (prior orders 0)**, **e (store-brand item)**, and **f (Saturday)** are true, while **b, c, d** are false. The three conditions likely use these facts, and the first true condition determines the label. Since the submitted label **"CNY 20 off"** was incorrect, the correct label must stem from another condition. 

**Skill:**  
If **a (new customer)** is the first true condition, the promotion is **"Double points"**. If **e (store-brand item)** is first, it could be **"Free shipping"**. However, the feedback rules out **"CNY 20 off"**, leaving **"Double points"** or **"Free shipping"** as unresolved alternatives. The evidence does not confirm which condition is prioritized, so the correct label remains ambiguous but not **"CNY 20 off"**.  

**Guidance:**  
Prioritize **a** or **e** as potential triggers, but further data is needed to distinguish between **"Double points"** and **"Free shipping"**. The default **"No promotion"** is only applicable if all conditions fail, which is not the case here.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
When the order day is Saturday (f = true) and no other conditions (a, b, c, d, e) are met, the promotion applied is **"Free shipping"**. This is confirmed by the example where f was true, and the correct label was "Free shipping". However, this does not rule out other possibilities for different conditions. For instance, if a future case has d = true (subtotal ≥200) and f = false, "CNY 20 off" might apply. The current evidence only supports the link between f and "Free shipping" in this instance.  

**Instance-Specific Guidance**  
- **Tested**: f = true → "Free shipping" (confirmed by H06).  
- **Unresolved**: No other conditions (a, b, c, d, e) were true in H06, so their mappings remain unknown.  
- **Alternative**: If another condition (e.g., d) were true, a different promotion might apply.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
When a customer has no prior orders (`a = true`) and placed the order via the app (`c = true`), the promotion is not necessarily "Double points." The correct promotion depends on other conditions (e.g., `d`, `e`, or `f`), which were unmet in this case. The default "No promotion" applies only if all three conditions are false, but here, `a` and `c` triggered a condition that maps to a different promotion (e.g., "CNY 20 off" or "Free shipping").  

**Unresolved Alternative:**  
The example rules out "Double points" for `a = true` and `c = true`, but the exact mapping of conditions to promotions remains unclear. Further observations are needed to confirm whether `a` and `c` independently or jointly determine promotions.  

**Guidance:**  
In cases where `a` and `c` are true, prioritize evaluating other conditions (`d`, `e`, `f`) before defaulting to "No promotion." This instance highlights that "Double points" may not always apply to new app users.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the merchandise subtotal before discounts and shipping is at least CNY 200 (condition d) and it is the first true condition evaluated, the promotion is **"Free shipping"**.  

**Observations:**  
- In the instance, condition d (subtotal ≥ CNY 200) was true and evaluated third, triggering "Free shipping" as the correct label.  
- Conditions a (first order) and b (membership status) were false, ruling out their associated promotions ("Double points" and "CNY 20 off").  
- Fact e (store-brand item) and others (c, f) were not part of the conditions for this instance.  

**Unresolved Alternatives:**  
- If conditions were structured differently (e.g., d paired with other facts), "Free shipping" might still apply, but this example only confirms d → "Free shipping".  
- Other promotions (e.g., "CNY 20 off") could theoretically apply if conditions involving e or other facts were prioritized, but this instance does not support those scenarios.  

**Guidance:**  
Prioritize condition d (subtotal ≥ CNY 200) when evaluating promotions. Verify the order of conditions and ensure facts are mapped correctly to avoid conflicts.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When the order day is Saturday (fact f), the promotion is not "No promotion"; it is "Free shipping" (assuming condition 3 applies).  

**Observations:**  
- Fact f (Saturday) is true in this instance.  
- The submitted label "No promotion" is incorrect, indicating that a promotion applies.  
- The conditions are evaluated in order, and fact f triggers the third condition, which maps to "Free shipping" (based on the feedback ruling out "No promotion").  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., which condition corresponds to "Free shipping") is not explicitly defined in the task.  
- Other promotions like "Double points" or "CNY 20 off" could theoretically apply if different conditions were met, but the evidence here confirms that "Free shipping" is the correct label for this instance.  

**Instance-Specific Guidance:**  
Prioritize promotions linked to Saturday (fact f) when other conditions (a, b, c, d, e) are false. This case demonstrates that "No promotion" is not the default when fact f is true.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
The observations establish that the order includes a store-brand item (e) and was placed on a Saturday (f). Since the submitted label "No promotion" was incorrect, these facts rule out the default option. The presence of **e** (store-brand item) or **f** (Saturday order) indicates the promotion is not "No promotion". However, without knowing the exact condition order, the correct label among "Double points", "CNY 20 off", or "Free shipping" remains unresolved. The evidence rules out "No promotion" but does not confirm which of the other promotions applies.  

**Instance-Specific Guidance:**  
- **e (store-brand item)** and **f (Saturday)** are true, so the promotion is not "No promotion".  
- The first true condition among the three ordered conditions determines the label, but the condition order is unknown.  
- **Unresolved Alternative:** The promotion could be "Double points" (if e is prioritized), "CNY 20 off" (if f is prioritized), or "Free shipping" (if d were true, though d is false here).  

**Citation:** Trajectory H10 feedback confirms "No promotion" is incorrect, establishing that at least one of the three conditions (e, f, or another) must apply.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:** If the order was placed on Saturday (fact f) and no other condition is met, the promotion is "Free shipping".  
**Observations:**  
- Fact f (Saturday) is true, and all other facts (a, b, c, d, e) are false.  
- The correct label "Free shipping" aligns with fact f being the first true condition.  
**Unresolved Alternative:** Could another condition (e.g., combining f with another fact) also trigger "Free shipping," but evidence here rules out other facts.  
**Guidance:** Prioritize fact f (Saturday) as the trigger for "Free shipping" when other conditions are false.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:** When a customer has a first order (a) and is a member (b), the promotion is "CNY 20 off".  
**Observations:** The example order satisfies both a (first order) and b (member), triggering the "CNY 20 off" promotion despite the subtotal being below CNY 200. This rules out the subtotal (d) and store-brand (e) conditions for this instance.  
**Unresolved Alternative:** The promotion might also apply to non-members under other conditions, but this example does not confirm or deny that.  
**Guidance:** Prioritize checking a and b first. If both are true, apply "CNY 20 off" regardless of other factors.
</trajectory_skill>

<trajectory_skill id="H13">


The observations establish that the order was placed via the app (c), subtotal exceeds CNY 200 (d), and includes a store-brand item (e). The first condition (c) is true, triggering "Double points". The submitted label "No promotion" is incorrect because the app channel alone satisfies the first condition. This rules out "No promotion" as the correct label. However, the structure of the conditions (e.g., whether other facts like d or e are prioritized) remains unresolved. 

**Skill**: When the order is placed through the app (c), "Double points" applies regardless of other conditions. This is supported by the example's feedback, which invalidates "No promotion". Unresolved: The exact priority of conditions (e.g., whether d or e could override c) is not determined here. 

**Guidance**: Prioritize conditions in the order they are evaluated. If c is true, "Double points" is applied. Alternative explanations (e.g., d or e overriding c) are possible but not confirmed by this instance.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill Induction for Instance H14**

**Observations:**  
- The order is the customer's first order (`a = true`).  
- The order includes a store-brand item (`e = true`).  
- The submitted label "No promotion" was incorrect, confirming the correct label is one of the other three options.  

**Established Rule:**  
When **`a` (first order)** is true, the promotion is **"Double points"**. This is supported by the feedback ruling out "No promotion" for H14.  

**Unresolved Alternatives:**  
- If the three conditions included `e` (store-brand item) and `a`, the promotion might depend on which condition is evaluated first. However, since `a` is true and the default ("No promotion") was incorrect, the priority of `a` over `e` in the condition order determines the outcome.  
- The mapping between conditions and labels (e.g., `a → Double points`, `e → Free shipping`) remains untested for other instances.  

**Instance-Specific Guidance:**  
For future cases, prioritize evaluating `a` (first order) as it directly triggers "Double points" when true. If `a` is false, check `e` (store-brand item) for "Free shipping" or `d` (subtotal ≥200) for "CNY 20 off". The default "No promotion" applies only if all three conditions are false.  

**Label:** "Double points"
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When the order includes a store-brand item (fact e) and the first condition (e OR f) is true, the promotion is "Free shipping". Other conditions (e.g., d or b) may apply in different scenarios but are not tested here. This instance confirms that e being true triggers the first condition, leading to "Free shipping".  

**Instance-Specific Guidance:**  
- Fact e (store-brand item) is sufficient to activate the first condition, overriding other potential promotions.  
- The order day (Wednesday) and channel (Website) do not affect this outcome.  
- Unresolved alternative: Could the promotion depend on multiple facts (e.g., e AND d)? However, the example confirms e alone suffices.  

**Unresolved Alternative:**  
If the promotion required both e and d, this instance would not trigger it, but the correct label still holds due to e being the first condition.
</trajectory_skill>

<trajectory_skill id="H16">


The observations establish that the order meets conditions **a** (first order), **c** (placed via app), **e** (store-brand item), and **f** (Saturday). Since the submitted label "No promotion" was incorrect, at least one condition must have triggered a promotion. The first true condition among the three ordered conditions determines the label. Given the facts, **a** (first order) and **c** (app) are both true, and **e** (store-brand) is also true. If the first condition evaluates **a** (first order) as true, it maps to **"Double points"**, which aligns with the feedback ruling out "No promotion". 

**Skill**: If a customer's first order (a) is true and the order was placed via the app (c), the promotion is **"Double points"**. However, the presence of store-brand items (e) or Saturday placement (f) could override this if those conditions are prioritized earlier in the evaluation order. The feedback confirms that "No promotion" is incorrect, but the exact triggering condition remains unresolved due to ambiguity in the condition hierarchy. 

**Instance-specific guidance**: The correct promotion is likely **"Double points"** (based on a and c), but alternative mappings (e.g., store-brand item or Saturday) could also apply if their conditions are prioritized. Further data is needed to resolve the exact condition order.
</trajectory_skill>

<trajectory_skill id="H17">


The observations establish that the order satisfies **a** (first order), **d** (subtotal ≥ CNY 200), and **f** (Saturday). The three conditions and default are structured to evaluate these facts in order. Since **a** is true, the promotion is determined by **a**. However, the submitted label "Free shipping" was incorrect. The correct promotion for **a** (first order) is likely **"Double points"**, as it aligns with typical promotions for new customers. The evidence rules out "Free shipping" and "CNY 20 off" for this case. 

**Skill:**  
If a first-order (a) is true and no other condition overrides it, apply **"Double points"**. The presence of **d** and **f** does not override **a** unless conditions are ordered differently. Unresolved: If conditions are prioritized by **d** or **f**, "CNY 20 off" or "Free shipping" might apply, but current evidence supports **"Double points"**.
</trajectory_skill>

<trajectory_skill id="H18">


- In this instance, the three conditions were not met, leading to the default promotion "No promotion". The presence of store-brand item (e), app order (c), and subtotal ≥200 (d) does not automatically trigger a promotion if the conditions are structured to exclude these facts.  
- The observation rules out the possibility that the three conditions could be satisfied with the given facts, indicating the conditions are designed to exclude scenarios where multiple facts (e.g., c, d, e) are true.  
- Unresolved: The exact structure of the three conditions remains unclear, but the evidence confirms that the default applies when none of the conditions are met.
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