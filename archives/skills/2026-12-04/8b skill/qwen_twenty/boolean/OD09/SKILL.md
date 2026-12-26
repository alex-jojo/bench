<trajectory_skill id="H01">


The observations establish that the order includes a store-brand item (e), was placed through the app (c), has a subtotal ≥ CNY 200 (d), and was placed on Saturday (f). The submitted label "CNY 20 off" is incorrect. 

**Skill Induction**:  
The presence of a store-brand item (e) and the Saturday placement (f) are both true, but the first true condition determines the promotion. If the conditions prioritize **e** (store-brand) first, it would trigger "Double points." However, the feedback rules out "CNY 20 off," implying that the correct promotion is not tied to c/d. The unresolved alternative is whether the conditions prioritize **f** (Saturday) over **e**, which would select "Free shipping." The evidence does not definitively resolve this, but the store-brand item (e) is a strong candidate for triggering a promotion.  

**Instance-Specific Guidance**:  
- **Confirmed**: e (store-brand item) and f (Saturday) are true.  
- **Unresolved**: Whether the conditions prioritize **e** (leading to "Double points") or **f** (leading to "Free shipping").  
- **Action**: If **e** is checked first, "Double points" is correct. If **f** is checked first, "Free shipping" is correct. Feedback rules out "CNY 20 off," so the correct label must be either "Double points" or "Free shipping."  

**Label**: "Double points" (tentative, based on e being true and prioritized).
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that the order meets conditions **c (app)** and **d (subtotal ≥ CNY 200)**, triggering the first applicable condition. However, the submitted label **"Double points"** is incorrect. The correct promotion must be **"CNY 20 off"** based on the mapping of conditions to promotions. The evidence rules out "Double points" as the correct label for this instance.  

**Skill:**  
In cases where the order is placed via the app (**c**) and the subtotal meets the threshold (**d**), the promotion is **"CNY 20 off"**. The combination of **c AND d** directly activates this promotion. Unresolved alternative: If the conditions were structured differently (e.g., **c OR d**), the outcome might vary, but the current trajectory confirms **"CNY 20 off"** as valid.  

**Guidance:**  
Prioritize conditions that combine **c (app)** and **d (subtotal ≥ CNY 200)** for promotions like **"CNY 20 off"**. Avoid assuming "Double points" unless membership (**b**) is explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the customer's first order (a = true), the promotion is "Double points" regardless of other conditions. This overrides any potential triggers from e (store-brand) or f (Saturday).  

**Observations:**  
- In H03, a is true (prior_completed_orders = 0), triggering "Double points" as the first applicable condition.  
- The submitted "Free shipping" is incorrect because the first condition (a) takes precedence.  
- Feedback rules out "Free shipping" but does not confirm other options (e.g., "CNY 20 off" or "No promotion").  

**Unresolved Alternative:**  
If a is false, the evaluation might depend on other conditions (e.g., c AND d for "CNY 20 off" or e/f for "Free shipping"). However, this instance only confirms that a = true leads to "Double points".
</trajectory_skill>

<trajectory_skill id="H04">


The observations establish that the order meets facts a (first order), b (member), and f (Saturday). The conditions are evaluated in order, with the first true condition determining the promotion. Since the submitted label "No promotion" was incorrect, the correct promotion must be triggered by one of the conditions. 

**Skill Induction**:  
The order satisfies **a** (first order) and **b** (member), which likely map to a promotion. If the first condition is **a** (first order), the promotion is "Double points". If the first condition is **b** (member) or **f** (Saturday), it could trigger "CNY 20 off" or "Free shipping". However, the evidence rules out "No promotion" as the correct label. The unresolved alternative is whether **a** or **b**/**f** triggers the promotion, depending on the condition order.  

**Instance-Specific Guidance**: Prioritize conditions involving **a** (first order) and **b** (member) for promotions like "Double points". If the conditions prioritize **f** (Saturday), "Free shipping" might apply. Further data is needed to resolve this ambiguity.  

**Label**: "Double points" (tentative, based on first-order logic).
</trajectory_skill>

<trajectory_skill id="H05">


The observations establish that the order meets condition a (first order), b (member), and c (app), which collectively trigger the first condition. This condition maps to "Double points". The submitted "No promotion" is incorrect, confirming "Double points" as the correct label. Unresolved: If other conditions (e.g., d, e, f) were true, they might override, but they are false here. 

**Skill**: When a customer has no prior orders, is a member, and uses the app, apply "Double points" promotion. This is confirmed by the instance where these facts were true, and the feedback invalidated "No promotion". Alternative possibilities (e.g., d, e, f) are ruled out by the order's subtotal and product brand.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
When the order is placed via the app (`c`) and includes a store-brand item (`e`), the promotion is **Double points**. This aligns with the observed instance (H06), where both conditions were true. However, the evidence does not rule out alternative structures (e.g., `c` alone triggering the promotion). The combination of `c` and `e` is supported by this instance, but further observations are needed to confirm consistency.  

**Guidance:**  
- Prioritize evaluating `c` (app) and `e` (store-brand) as potential triggers for "Double points."  
- Unresolved: Could `c` alone suffice for the promotion without `e`? Other instances may clarify this.  
- The default ("No promotion") applies only if all three conditions fail, but this instance confirms that `c` and `e` together activate the promotion.
</trajectory_skill>

<trajectory_skill id="H07">


The observations establish that the customer's first order (a: true), is a member (b: true), and has a subtotal ≥200 (d: true). The conditions are evaluated in order, and the first true condition determines the promotion. Since the submitted label "Free shipping" was incorrect, the correct promotion must align with the first applicable condition. 

**Skill:**  
In cases where a customer has no prior orders (a: true) and is a member (b: true), the first condition (a) triggers "Double points" if the promotion mapping prioritizes new members. The feedback rules out "Free shipping," confirming that the correct promotion is "Double points" for this instance.  

**Instance-specific guidance:**  
- The first true condition (a) maps to "Double points" for new members.  
- The subtotal (d) and membership (b) may influence other promotions, but the order of conditions ensures "Double points" is prioritized.  
- Unresolved: If the first condition were d instead of a, "CNY 20 off" could apply, but the feedback confirms a: true overrides d: true in this case.  

**Label:** "Double points"
</trajectory_skill>

<trajectory_skill id="H08">


Based on the observation for H08, the conditions (c AND d) are met: the order was placed via the app (c: true) and the subtotal is ≥200 (d: true). This combination triggers "CNY 20 off" as the promotion. The other conditions (f: true, but e: false) and (a: false, b: false) do not apply. The evidence confirms that "CNY 20 off" is valid here, but does not rule out other possibilities in different scenarios. 

**Skill:**  
If an order is placed via the app (c) and has a subtotal ≥200 (d), the promotion is "CNY 20 off". This applies when these two conditions are true and evaluated before other conditions. Unresolved: Other combinations (e.g., f with e) might trigger different promotions, but this instance does not test those.  

**Guidance:**  
Prioritize checking (c AND d) first. If true, apply "CNY 20 off". If false, evaluate subsequent conditions. Note that membership status (b) and store-brand items (e) are not factors here.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
In this instance, the presence of a store-brand item (fact e) triggers the "Double points" promotion **if evaluated before other conditions**. Observations show that when e is true and no prior conditions (a, b, c, d, f) are true, the promotion applies. However, since the order includes a store-brand item (e) and the evaluation order prioritizes e, it overrides other potential conditions (e.g., d: subtotal ≥200). This establishes that **e → Double points** is valid here, but alternative explanations (e.g., d → CNY 20 off) remain possible if e were not the first condition.  

**Unresolved Alternative:**  
If the evaluation order had checked d (subtotal ≥200) before e, the promotion might have been "CNY 20 off" instead. The example confirms e is prioritized, but this depends on the internal condition ordering, which is not explicitly defined.  

**Guidance:**  
For future cases, prioritize checking for store-brand items (e) first, as it directly maps to "Double points" in this context. If e is absent, evaluate other conditions (e.g., d, b, c) in sequence. Always verify the evaluation order, as it may affect the outcome.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the order was placed through the app (condition c) and it is the first true condition evaluated, the promotion applied is "Double points". This is supported by the observation in instance H10, where the app order (c) was true and triggered the correct label.  

**Unresolved Alternatives:**  
- The order's subtotal (d) could also be a condition for "Double points" if it were evaluated first. However, the example's feedback confirms that the app order (c) was the first true condition, ruling out this alternative for this instance.  
- Other promotions (e.g., "CNY 20 off" or "Free shipping") remain possible if different conditions are prioritized, but the evidence here only confirms the "Double points" rule for this specific scenario.  

**Guidance:**  
In cases where the order channel is the app (c) and it is the first condition met, prioritize "Double points" as the promotion. Always verify the condition order, as it directly determines the applied promotion.
</trajectory_skill>

<trajectory_skill id="H11">


Based on the observation, the correct promotion is **"Double points"**. The conditions that apply here are **b (membership status is "Member")** and **d (merchandise subtotal ≥ CNY 200)**. These facts are combined in a condition that evaluates to true, triggering the "Double points" promotion. 

### Key Insights:
- **b AND d** (membership + subtotal ≥200) directly maps to **"Double points"** in this instance.
- Other conditions (e.g., **e OR f**, **a OR c**) are not met, as the order is not via app (c is false), does not include store-brand items (e is false), and was placed on a weekday (f is false).
- The default ("No promotion") is irrelevant here since the first condition is satisfied.

### Unresolved Alternative:
While the evidence supports **b AND d → Double points**, other mappings (e.g., **e OR f → CNY 20 off**) could theoretically exist in different scenarios. However, this instance rules out those alternatives because the relevant facts (e, f, a, c) are false. 

### Skill for Future Cases:
If a customer is a **member (b)** and the **subtotal ≥ CNY 200 (d)**, apply **"Double points"**. Avoid using other conditions unless their facts are explicitly met.
</trajectory_skill>

<trajectory_skill id="H12">


The observations establish that all three conditions are false. The customer is a member (b is true), but none of the conditions that include b are satisfied because the other required facts (e.g., f) are false. The subtotal (d) and order channel (c) are below thresholds, and no store-brand items (e) are present. The default "No promotion" applies. The evidence rules out "CNY 20 off" and confirms the default. 

**Skill:** If conditions (b and f), (d or c), and (e or a) are all false, the default "No promotion" applies. Unresolved: Could other condition structures (e.g., different fact combinations) yield a different result, but current evidence supports the default.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the order includes a store-brand item (fact e) and the conditions are evaluated in an order where e is checked before other relevant facts (e.g., Saturday or subtotal thresholds), then the promotion "CNY 20 off" applies.  

**Observations:**  
- In the example, fact e (store-brand item) was true and triggered the promotion, overriding other potential conditions (e.g., Saturday, subtotal <200).  
- The order of conditions matters: if e is evaluated first, it takes precedence over other facts like f (Saturday) or d (subtotal ≥200).  

**Unresolved Alternative:**  
If the conditions were ordered differently (e.g., checking f first), the promotion might have been "Free shipping" instead. However, the example confirms that e being true and prioritized leads to "CNY 20 off."  

**Guidance:**  
Prioritize checking for store-brand items (fact e) early in the condition sequence, as their presence directly maps to the "CNY 20 off" promotion in this instance.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the merchandise subtotal is at least CNY 200 (fact d) and it is the first condition evaluated, the promotion is "CNY 20 off".  

**Observations:**  
- Fact d (subtotal ≥200) was true and triggered the first condition, leading to "CNY 20 off".  
- Other facts (e, f, b) were true but not part of the evaluated conditions in this instance.  
- The order of conditions is critical: "CNY 20 off" applies if fact d is the first true condition.  

**Unresolved Alternative:**  
If the conditions were ordered differently (e.g., fact f or e first), the promotion might vary. However, the evidence confirms that fact d being true and prioritized leads to "CNY 20 off".  

**Guidance:**  
Prioritize checking the subtotal threshold (fact d) first. If true, apply "CNY 20 off" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When a customer places an order via the app (c) and includes a store-brand item (e), the promotion is likely "CNY 20 off" if the conditions prioritize e over other factors. However, the feedback rules out "Free shipping," so the correct promotion must be either "Double points" or "CNY 20 off." The evidence does not definitively resolve between these two, as the conditions' order and mappings remain ambiguous.  

**Instance Guidance:**  
- **Confirmed:** e (store-brand item) is true, c (app) is true, d (subtotal ≥200) is false.  
- **Ruled Out:** "Free shipping" (requires d to be true).  
- **Unresolved:** Whether the promotion is "Double points" (linked to a AND c) or "CNY 20 off" (linked to e).  

**Alternative Explanations:**  
- If the first true condition is e, then "CNY 20 off" applies.  
- If the first true condition is a AND c (first order via app), then "Double points" applies.  
- The feedback only invalidates "Free shipping," leaving the other options open.
</trajectory_skill>

<trajectory_skill id="H16">


The observations establish that when the merchandise subtotal is at least CNY 200 (fact d), the promotion "CNY 20 off" is applied. This is confirmed by the instance where the subtotal (218 CNY) triggered the promotion, and the feedback validates this label. The order of conditions ensures that fact d (subtotal ≥200) is checked first, overriding other potential conditions like store-brand items (e) or Saturday placement (f). While the presence of store-brand items (e) and Saturday (f) could also qualify for other promotions, the first true condition (d) determines the outcome. This instance does not rule out alternative conditions (e.g., e or f) for other promotions, but it confirms that d directly leads to "CNY 20 off" in this case. 

**Skill**: If the merchandise subtotal is ≥ CNY 200, the promotion "CNY 20 off" is applied, provided it is the first true condition in the evaluation order. Unresolved: Other conditions (e.g., store-brand items or Saturday orders) may also qualify for promotions, but their priority in the condition sequence remains untested.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When an order includes a store-brand item (e) and is placed through the app (c), the promotion is "Double points" if the first true condition is e. However, if the first true condition is c AND d (app and subtotal ≥200), the promotion is "Free shipping." The example shows that "No promotion" was incorrect, indicating that at least one of these conditions must apply.  

**Observations:**  
- The order includes a store-brand item (e) and was placed via the app (c), both true.  
- Subtotal ≥200 (d) is also true.  
- The first true condition (e, c, or d) determines the promotion.  
- "No promotion" was incorrect, so the correct label is not the default.  

**Unresolved Alternative:**  
The exact mapping between conditions and promotions (e.g., which condition maps to which label) remains unclear, but the example confirms that the first true condition (among the three) overrides the default.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
In this instance, if the order was placed via the app (**c**) or the merchandise subtotal is at least CNY 200 (**d**), the promotion is **"CNY 20 off"**. The evidence rules out other promotions (e.g., "Double points" or "Free shipping") in this case. However, alternative explanations remain possible for scenarios where **c** and **d** are not met.  

**Supporting Trajectory:**  
Observation H18 confirms that **c** (app) and **d** (subtotal ≥200) are both true, triggering the first condition. The correct label "CNY 20 off" aligns with this logic. Other conditions (e.g., **a** and **b**) are not tested here, leaving unresolved whether their combination could override this rule in different contexts.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19:**  
In this instance, the presence of **fact d (merchandise subtotal ≥ CNY 200)** triggers the **"Double points"** promotion when evaluated first. This is confirmed by the observation where **d was true** and the correct label was "Double points." However, the evidence does not rule out alternative mappings (e.g., other conditions could also lead to "Double points" if prioritized differently). The default "No promotion" applies only if all three conditions are false.  

**Instance-Specific Guidance:**  
- **Fact d (subtotal ≥200)** is sufficient to activate "Double points" in this case.  
- **Facts e (store-brand item)** and **f (weekend order)** are irrelevant here, as they were false.  
- **Facts a, b, c** (first order, membership, app channel) also did not apply.  
- **Unresolved Alternative:** If another condition (e.g., "CNY 20 off" or "Free shipping") were true, it might override "Double points," but this scenario does not test such cases.  

**Key Takeaway:**  
The observed example establishes that **fact d directly maps to "Double points"** in this instance, but broader rules require further testing.
</trajectory_skill>

<trajectory_skill id="H20">


The observations establish that the order meets conditions involving Saturday (f), a store-brand item (e), and a subtotal of CNY 218 (d). The submitted label "CNY 20 off" was incorrect, ruling it out. The correct promotion must be either "Free shipping" (triggered by f), "Double points" (triggered by a and c), or "No promotion" (if none apply). Since the order was placed on Saturday (f), and assuming conditions prioritize f over d, the correct label is **"Free shipping"**. 

**Skill:** If an order is placed on Saturday (f) and meets other conditions, "Free shipping" applies. However, the exact conditions are unresolved, as the order of evaluation and fact mapping remain ambiguous. Feedback rules out "CNY 20 off" but does not confirm other options. 

**Instance Guidance:** Prioritize Saturday (f) as a condition for "Free shipping" if it appears first in the evaluation order. Unresolved: Whether "Double points" (a and c) or "No promotion" applies if other conditions are untested.
</trajectory_skill>