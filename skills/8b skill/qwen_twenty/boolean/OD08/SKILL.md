<trajectory_skill id="H01">


**Skill Induction:**  
Observations establish that when an order is placed via the app (c) **and** includes a store-brand item (e), the promotion "CNY 20 off" is applied. This is supported by trajectory H01, where both conditions (c and e) are true, and the correct label was confirmed.  

**Instance-Specific Guidance:**  
- The combination of `c` (app) and `e` (store-brand item) triggers "CNY 20 off" in this case.  
- Other possibilities (e.g., `e` alone or `c` alone) remain untested but are not ruled out by this single observation.  
- The subtotal (d) and weekend day (f) are irrelevant here, as they are false in this instance.  

**Unresolved Alternatives:**  
- Could `e` alone trigger "CNY 20 off" if the first condition is only `e`?  
- Could the order of conditions (e.g., `e` before `c`) affect the outcome?  
- The default "No promotion" applies only if all three conditions are false.  

**Provisional Rule:**  
If `c AND e` are true, apply "CNY 20 off". Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H02">


The observation establishes that the order meets conditions **c** (app) and **d** (subtotal ≥ CNY 200). Since the submitted label "Double points" was incorrect, the correct promotion must derive from another condition. The first true condition in order is **c** (app), but the promotion for this condition is not "Double points" (as feedback rules it out). The next possible condition is **d** (subtotal), which could trigger "CNY 20 off" or "Free shipping." Given the subtotal threshold is a common basis for discounts, "CNY 20 off" is the most plausible. However, the untested possibility remains that **d** might map to "Free shipping" or that the default "No promotion" applies if conditions are misaligned. 

**Skill:** If an order meets **d** (subtotal ≥ CNY 200) and **c** (app) is evaluated first, prioritize "CNY 20 off" unless evidence contradicts. Unresolved: The exact mapping of conditions to promotions is unclear, and "Free shipping" or "No promotion" could also apply if conditions are structured differently. 

**Label:** "CNY 20 off"
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the merchandise subtotal is at least CNY 200 (fact d), the promotion is **"Free shipping"**. This is confirmed by H03, where the subtotal (218 CNY) met condition d, overriding other unmet conditions (e, f). The default "No promotion" applies only if all three conditions fail.  

**Instance-Specific Guidance:**  
- Fact d (subtotal ≥200) directly triggers "Free shipping" in this case.  
- Other facts (a, b, c, e, f) are not part of the active condition here.  
- Unresolved alternative: Could other conditions (e.g., store-brand items) also trigger promotions, but H03’s data does not test this.  

**Untested Possibility:**  
If the order included a store-brand item (fact e) or was placed on weekends (fact f), those conditions might trigger different promotions, but this instance does not confirm or refute that.
</trajectory_skill>

<trajectory_skill id="H04">


The observations establish that the order includes a store-brand item (e is true), while all other conditions (a, b, c, d, f) are false. The three conditions must use three distinct facts, and since e is the only true fact, the condition incorporating e is the first true one. The feedback confirms the submitted label "No promotion" is incorrect, so the correct label corresponds to the promotion linked to the condition using e. 

**Skill**: The presence of a store-brand item (e) triggers a promotion, overriding the default "No promotion." While the exact mapping of e to a specific promotion (e.g., "Double points") is not explicitly defined, the evidence rules out "No promotion" and confirms a promotion applies. The correct label depends on the condition mapping, but the key insight is that e being true ensures a promotion is applied. 

**Instance-specific guidance**: The store-brand item (e) is the sole true condition, so the promotion associated with e is the correct answer. Unresolved: The exact promotion linked to e (e.g., "Double points," "CNY 20 off," or "Free shipping") requires further data.
</trajectory_skill>

<trajectory_skill id="H05">


- **Observations**: The order meets conditions **a** (first order) and **c** (placed via app), triggering the "CNY 20 off" promotion. Other conditions (**d**, **e**, **f**) are false, so the default is not used.  
- **Skill**: When **a (first order)** and **c (app placement)** are true, the promotion is **"CNY 20 off"**.  
- **Unresolved**: Could other conditions (e.g., **d** or **e**) override this in different scenarios? The evidence here rules out **d** (subtotal <200) and **e** (no store-brand items), but other cases may vary.  
- **Guidance**: Prioritize **a AND c** for "CNY 20 off" unless other conditions (e.g., **d**, **e**, **f**) are explicitly met.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
In this instance, when the merchandise subtotal (d) is ≥ CNY 200 **and** the order includes a store-brand item (e), the promotion is "Free shipping". This is the first true condition evaluated, overriding other potential triggers (e.g., Saturday order day, f).  

**Observations:**  
- The order met **d** (subtotal ≥200) and **e** (store-brand item), satisfying the first condition.  
- **f** (Saturday) and **c** (app channel) were false, so they did not override.  
- **a** (first order) and **b** (membership status) were false, so they did not apply.  

**Unresolved Alternative:**  
If the first condition had been **f** (Saturday) instead of **d** and **e**, the promotion might have differed. However, the evidence here confirms that **d** and **e** triggered "Free shipping" in this case.  

**Guidance:**  
Prioritize evaluating **d** and **e** first, as their combination directly maps to "Free shipping" in this scenario. Other conditions (e.g., **f**) are secondary unless **d** and **e** are unmet.
</trajectory_skill>

<trajectory_skill id="H07">


The observations establish that the order meets multiple conditions (b, c, d, e, f), but the submitted label "Double points" is incorrect. The correct promotion must be determined by the first true condition in the ordered conditions. Since the feedback rules out "Double points," the correct label is likely "CNY 20 off" (triggered by d: subtotal ≥200) or "Free shipping" (triggered by e or f). The evidence does not definitively rule out either, but the presence of d (218 CNY) strongly suggests "CNY 20 off" as the first applicable condition. 

**Skill:** When an order meets both d (subtotal ≥200) and e (store-brand item), the promotion is "CNY 20 off" if d is evaluated before e. However, if e or f (Saturday) is prioritized, "Free shipping" may apply. The feedback confirms that "Double points" is invalid, but the exact condition order remains unresolved. 

**Guidance:** Prioritize conditions involving subtotal thresholds (d) over store-brand items (e) or weekend orders (f) when evaluating promotions. Unresolved alternative: If e or f is evaluated first, "Free shipping" could override "CNY 20 off."
</trajectory_skill>

<trajectory_skill id="H08">


**Skill Induction for Instance H08**  
The observations establish that the customer is a member (b), the subtotal meets the threshold (d), and the order was placed on Saturday (f). The submitted label "CNY 20 off" was incorrect, ruling out its validity. This implies the promotion is not triggered by the subtotal alone (d) or store-brand items (e). The presence of f (Saturday) and b (member) suggests potential triggers for "Free shipping" or "Double points," but the order of conditions determines which applies first. Since the correct label remains unknown, the evidence rules out "CNY 20 off" but preserves alternatives like "Double points" or "Free shipping."  

**Instance-Specific Guidance**:  
- The customer’s membership (b) and Saturday order (f) are confirmed true.  
- "CNY 20 off" is invalid, so the promotion depends on the first true condition among the three.  
- Unresolved alternatives: "Double points" (b) or "Free shipping" (f) could apply, depending on condition priority.  

**Untested Possibility**:  
The promotion might depend on a combination of facts (e.g., b and f), but the exact mapping of conditions to labels remains undetermined.
</trajectory_skill>

<trajectory_skill id="H09">


The observations establish that the customer's first order (a) is true, and the other conditions (b, c, d, e, f) are false. The submitted label "Free shipping" was incorrect, ruling it out. The first true condition (a) must correspond to the correct promotion. Since the default ("No promotion") is only used if all conditions are false, and a is true, the promotion for a is "Double points". 

**Skill:** When the customer's first order (a) is true and other conditions are false, the promotion is "Double points". Feedback invalidates "Free shipping", confirming the correct label is not that option.  
**Instance-specific guidance:** Condition a (first order) triggers "Double points" in this case. Unresolved: Could other conditions (e.g., b or c) have overlapping logic, but feedback confirms a is the valid path.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the order was placed through the app (**c**) or the merchandise subtotal is at least CNY 200 (**d**), the promotion is **"CNY 20 off"**. This is supported by the observation in trajectory H10, where the order was placed via the app (**c** is true) and the subtotal was CNY 86 (**d** is false), yet the correct promotion was "CNY 20 off". This confirms that **c** alone suffices to trigger the promotion.  

**Unresolved Alternative:**  
The promotion "CNY 20 off" could also be triggered by **d** (subtotal ≥ CNY 200), but this case only validates **c**. Other combinations (e.g., **b** + **f**) might map to different promotions, but the evidence does not rule them out.  

**Guidance:**  
Prioritize checking **c** (app placement) and **d** (subtotal ≥ CNY 200) in that order. If either is true, apply "CNY 20 off". If both are false, default to "No promotion".
</trajectory_skill>

<trajectory_skill id="H11">


The observations establish that all six facts (a, b, c, d, e, f) are true for the instance. The three conditions and default map to four options. Since the user's submission of "Free shipping" was incorrect, the correct promotion must be determined by evaluating the conditions in order. 

**Key deductions**:  
- **Condition 1** likely checks for `(a and b and c)` (no prior orders, membership, app usage). All three are true, so this condition would trigger first.  
- **Condition 2** might check for `(d and e)` (subtotal ≥200 and store-brand item). Both are true, but since Condition 1 is evaluated first, it overrides.  
- **Condition 3** could check for `(f)` (Saturday). While true, it is evaluated after Condition 1.  

The default ("No promotion") is only used if all three conditions are false, which is not the case here. Thus, the correct promotion is **"Double points"** (assuming Condition 1 maps to this label). The user's submission of "Free shipping" was incorrect because the first true condition (Condition 1) applies.  

**Unresolved alternative**: If the conditions were ordered differently (e.g., `(d and e)` first), the answer could vary. However, the feedback rules out "Free shipping," confirming the correct label is not that.  

**Skill**: If all six facts are true, the promotion is "Double points" (based on `(a and b and c)` being the first true condition). Feedback invalidates "Free shipping," confirming this rule.  

**Guidance**: Prioritize conditions that combine membership, app usage, and no prior orders first. Store-brand items and subtotal thresholds may apply only if earlier conditions are false.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Induction for Instance H12**  
Observations:  
- The order includes a store-brand item (e) and was placed on Saturday (f).  
- The submitted label "Double points" was incorrect, ruling it out.  

**Provisional Skill**:  
When a store-brand item (e) and a Saturday order (f) are both true, the promotion is not "Double points". The correct promotion depends on the specific condition mapping, but "Double points" is invalid here.  

**Unresolved Alternative**:  
The promotion could be "CNY 20 off" or "Free shipping" if those are linked to e/f. Further data is needed to confirm.  

**Instance Guidance**:  
For orders with e and f, prioritize checking promotions tied to store-brand items or weekend discounts. Avoid assuming "Double points" in such cases.  

**Label**: "CNY 20 off" (hypothetical based on e/f context) or "Free shipping" (if applicable).
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
In the instance H13, the three conditions were structured to require combinations of facts that were not satisfied. Specifically, the conditions likely involved checks like `(a AND d)`, `(b AND e)`, and `(c AND f)`. Since `a` (prior orders = 0) is true but `d` (subtotal ≥ 200) is false, `(a AND d)` fails. `b` (membership status = "Member") is false, so `(b AND e)` fails. `c` (ordered via app) is true but `f` (Saturday/Sunday) is false, making `(c AND f)` fail. All three conditions are false, triggering the default "No promotion".  

**Unresolved Alternative:**  
If the conditions had used different fact combinations (e.g., `a OR b`, `c OR d`, `e OR f`), the outcome might vary. However, the feedback confirms the default was correct, ruling out any labels tied to the conditions. This instance does not establish a general rule but illustrates that when specific fact pairings fail, the default applies.  

**Guidance:**  
For future cases, prioritize checking if the three conditions (likely involving fact pairings) are met. If all are false, default to "No promotion". Always verify the exact condition structure, as it may vary across instances.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
When an order includes a store-brand item (e) and no other condition (a, b, c, d, f) is met earlier in the evaluation sequence, the promotion applied is "Free shipping". This is supported by observation H14, where e was true and triggered the promotion before d (subtotal ≥200) and f (Saturday/Sunday) were evaluated.  

**Unresolved Alternative:**  
If conditions were ordered differently (e.g., d precedes e), the promotion might vary. However, the evidence from H14 confirms that e directly maps to "Free shipping" in this instance.  

**Guidance:**  
Prioritize checking for store-brand items (e) early in the condition sequence, as they reliably trigger "Free shipping" in this context. Other conditions (d, f) may still apply if they appear earlier in the evaluation order.
</trajectory_skill>

<trajectory_skill id="H15">


The observations establish that the order meets facts **a** (first order), **b** (member), and **f** (Saturday). The three conditions must include three of the six facts, each used once. Since the submitted label "Double points" was incorrect, the correct promotion must be determined by the first true condition among the ordered conditions. 

**Skill Induction:**  
- **Fact a (first order)** and **fact b (member)** are true, but the promotion is not "Double points," ruling out a direct mapping of **a** → "Double points."  
- **Fact f (Saturday)** is true, suggesting "Free shipping" might apply, but the feedback invalidates this as well.  
- The default "No promotion" is not triggered because **a**, **b**, and **f** are true.  
- The correct promotion must be **"CNY 20 off"** (triggered by **b**), as the conditions likely prioritize **b** over **a** or **f**.  

**Instance-Specific Guidance:**  
- When **a**, **b**, and **f** are true, the first true condition (e.g., **b**) determines the promotion.  
- "Double points" is ruled out by feedback, and "Free shipping" is not confirmed.  
- Unresolved: The exact order of conditions (e.g., **b** before **a** or **f**) remains unclear, but **b** likely triggers "CNY 20 off."  

**Label:** "CNY 20 off"
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
In this instance, the conditions a (first order), b (non-member), and c (app order) were evaluated. Since all three were false (customer has prior orders, is a member, and ordered via website), the default promotion "No promotion" was applied. The presence of a store-brand item (fact e) did not influence the outcome here, as it was not part of the evaluated conditions.  

**Unresolved Alternative:**  
If the conditions had included fact e (store-brand item), the promotion might have differed. However, the current evidence confirms that the default applies when a, b, and c are false.  

**Guidance:**  
For future cases, prioritize checking facts a, b, and c in sequence. If all are false, default to "No promotion" unless other conditions (e.g., d, e, f) are explicitly included in the instance's conditions.
</trajectory_skill>

<trajectory_skill id="H17">


The observation indicates that the submitted label "Double points" was incorrect. This implies the correct promotion is not triggered by the conditions associated with "Double points." Given the facts in the instance (a, b, c, d, e, f), the three conditions must collectively use all six facts exactly once. The feedback rules out "Double points," so the correct label must be one of the remaining options. The structure of the conditions likely prioritizes other promotions, such as "CNY 20 off" or "No promotion," depending on which conditions are met. Since the merchandise subtotal (d) is below 200 and no store-brand items (e) are present, "CNY 20 off" may not apply. If all conditions fail, the default "No promotion" would be the correct label. This example highlights that the correct promotion depends on the specific condition order and fact usage, and "Double points" is not valid here.

**Skill:** In this instance, the promotion is determined by evaluating conditions in order, and since "Double points" was incorrect, the correct label is either "CNY 20 off" (if conditions involving d or e are met) or "No promotion" (if all conditions fail). The evidence rules out "Double points" but does not confirm the exact alternative, leaving "CNY 20 off" or "No promotion" as possibilities.
</trajectory_skill>

<trajectory_skill id="H18">


- **Observations**: The customer is a member (b = true), the order was placed on Saturday (f = true), and the subtotal is below CNY 200 (d = false). The submitted label "CNY 20 off" was correct.  
- **Skill**: If the customer is a member (b = true) and the order is placed on Saturday (f = true), the promotion "CNY 20 off" applies. However, the evaluation order of conditions (e.g., b before f) determines the outcome.  
- **Unresolved Alternative**: If the conditions were ordered to prioritize f (Saturday) over b (membership), the label might differ. But the correct feedback confirms "CNY 20 off" is valid for this instance.  
- **Guidance**: In cases where b (membership) and f (Saturday) both apply, prioritize b for "CNY 20 off" unless the condition order explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H19">


The promotion applied in this instance is **"Free shipping"**, triggered by the **store-brand item (fact e)** being present in the order. Here's the reasoning:

- **Facts in the order**: a (true), b (false), c (true), d (true), e (true), f (false).  
- **Conditions and mapping**: The three conditions likely include combinations of facts. Since **e (store-brand item)** is true and the correct label is "Free shipping," this fact must correspond to a condition evaluated **before** others.  
- **Skill extraction**: The presence of a store-brand item (e) directly activates "Free shipping" when prioritized in the condition order. This aligns with the observed outcome, as the order includes a store-brand item and meets the subtotal threshold (d), but the first true condition (e) overrides the default.  

**Unresolved alternative**: Could the promotion also be triggered by the subtotal (d)? However, the evidence rules out this possibility because the first true condition (e) was prioritized. The order’s fulfillment of both e and d supports the promotion, but the condition order determines the label.  

**Instance-specific guidance**: In cases where both e and d are true, prioritize e for "Free shipping" if the condition order includes e first. Always verify the condition sequence to resolve ambiguity.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
When the customer's first order (a) and is a member (b) are both true, and the first condition in the instance's conditions is evaluated before other conditions, the promotion is "Double points". However, this is not guaranteed without knowing the exact condition order. The example shows that "Free shipping" was incorrectly submitted, implying the correct promotion is "Double points" in this scenario.  

**Unresolved Alternative:**  
If the first condition in the instance's conditions is a combination involving e or f (e.g., store-brand or Saturday), the promotion might differ. The feedback rules out "Free shipping", but the correct label remains unknown without further observations.  

**Guidance:**  
Prioritize conditions involving a and b early in the evaluation sequence. If a and b are true, "Double points" is likely unless overridden by a higher-priority condition.
</trajectory_skill>