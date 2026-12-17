<trajectory_skill id="H01">


The observation establishes that the order includes facts **b (Member)**, **c (App)**, **d (subtotal ≥200)**, **e (store-brand)**, and **f (Saturday)**. The submitted label **"CNY 20 off"** is incorrect, ruling it out. The correct promotion must be determined by the first true condition among the three evaluated in order. 

**Key deductions:**  
- **Fact f (Saturday)** is true, but the submission "CNY 20 off" is incorrect, implying this condition is not the first to trigger.  
- **Facts c and d** (App + subtotal ≥200) are both true, suggesting a potential condition for "Free shipping."  
- **Fact e** (store-brand) is true, which might align with "Double points."  

**Unresolved alternatives:**  
- The order of conditions could prioritize **e** (store-brand) over **c + d**, leading to "Double points."  
- Alternatively, **c + d** might trigger "Free shipping" if evaluated first.  

**Skill:**  
When a customer has a store-brand item (e) and/or meets conditions like App + subtotal ≥200 (c + d), the promotion depends on the evaluation order. Feedback rules out "CNY 20 off," so the correct promotion is either "Double points" (if e is prioritized) or "Free shipping" (if c + d is prioritized). The exact condition order remains unresolved.
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that in the instance where the order includes a store-brand item (e) and was placed on a Saturday (f), the promotion "CNY 20 off" was applied. This suggests that the first condition evaluated (likely e or f) triggered the promotion. However, the evidence does not definitively confirm which condition (e or f) was prioritized in the rule set. The presence of e and f together creates ambiguity, as both could theoretically apply. The correct label remains valid, but alternative explanations (e.g., f being the first condition) are not ruled out by this single observation. 

**Skill:** If an order includes a store-brand item (e) and is placed on a Saturday (f), the promotion "CNY 20 off" may apply, assuming the conditions are evaluated in an order that prioritizes e or f. However, the exact condition order remains unresolved.
</trajectory_skill>

<trajectory_skill id="H03">


The observations establish that all six facts (a, b, c, d, e, f) are true. The submitted label "CNY 20 off" was incorrect, so the correct promotion must be determined by the first true condition. Since **a** (first order) is true and likely evaluated first, the promotion is **"Double points"**. 

**Skill**: When a customer has a first order (a) and other conditions are true, the promotion is "Double points". The feedback rules out "CNY 20 off", but "Free shipping" or "No promotion" remain possible if conditions prioritize d/e/f. However, the first true condition (a) definitively triggers "Double points" in this setup. 

**Instance-specific guidance**: Prioritize fact a (first order) as the earliest condition. Unresolved: If conditions were structured to evaluate d/e/f first, "Free shipping" could apply, but the feedback confirms "Double points" is valid.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
In this instance, the promotion "Double points" is applied when the customer is a member (b), the order includes a store-brand item (e), or the subtotal is at least CNY 200 (d). The order day (f) and other facts are not tested here. While the example confirms that "Double points" applies when (d OR e) is true, the exact condition mapping remains unresolved. Other possibilities, such as (b AND f), could also trigger this promotion, but the evidence only rules out scenarios where none of the conditions are met.  

**Guidance:**  
- Prioritize conditions involving membership (b), store-brand items (e), or subtotal thresholds (d) for "Double points".  
- Unresolved: The role of the order day (f) in triggering promotions is unclear.  
- Example ID: H04 supports (d OR e) → "Double points".
</trajectory_skill>

<trajectory_skill id="H05">


Based on the observation where the merchandise subtotal (CNY 218) meets the threshold of ≥200 (fact **d**), the promotion "CNY 20 off" is applied. This confirms that **fact d** directly triggers the promotion. 

**Skill Induction:**  
When **merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200** (fact **d**) is true, the promotion "CNY 20 off" applies. Other conditions (e.g., membership status, order channel, or day of week) are irrelevant here.  

**Unresolved Alternative:**  
While the feedback confirms "CNY 20 off" as correct, the exact condition ordering (e.g., whether **d** is prioritized over other facts) remains implicit. However, the evidence rules out other promotions like "Free shipping" (which requires fact **f**) or "Double points" (which may depend on membership status, fact **b**).  

**Instance Guidance:**  
Prioritize checking **d** (subtotal ≥200) first, as it directly aligns with the observed promotion. Do not assume other conditions (e.g., app channel, store-brand items) apply unless explicitly stated.
</trajectory_skill>

<trajectory_skill id="H06">


The observations establish that all six facts (a-f) are false in this instance. Since the three conditions are constructed using these facts, and none are met, the default promotion applies. The submitted label "Free shipping" was incorrect, confirming the default is "No promotion". 

**Skill:** When all conditions (a-f) are false, the default promotion "No promotion" is applied. This instance rules out "Free shipping" as a valid label, but other promotions (e.g., "Double points", "CNY 20 off") remain possible in different scenarios. 

**Guidance:** Prioritize checking conditions in order, and if all are false, default to "No promotion". Unresolved: The exact mapping of conditions to promotions isn't fully specified, so alternative configurations could yield different results.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
When a customer has zero prior orders (a) and is a member (b), the promotion is "Double points". This is supported by the instance H07, where these conditions were met, and "CNY 20 off" was incorrectly submitted. The evidence rules out "CNY 20 off" for this scenario, but other possibilities (e.g., "Free shipping" via e and f) remain untested due to the priority of the first true condition.  

**Instance-Specific Guidance:**  
- **Confirmed:** a (zero prior orders) and b (member) trigger "Double points".  
- **Unresolved:** The presence of e (store-brand) and f (Saturday) could suggest "Free shipping" if conditions were evaluated later, but the first true condition (a + b) overrides this.  
- **Alternative:** If conditions were structured differently (e.g., prioritizing e + f), outcomes might vary, but current evidence supports "Double points" as the correct label for H07.
</trajectory_skill>

<trajectory_skill id="H08">


Based on the observation for H08, the promotion "Double points" was applied because the order included a store-brand item (fact e) and this condition was met before others. The order was placed on Saturday (fact f), but since e was the first true condition, it triggered the promotion. 

**Skill:**  
If an order includes a store-brand item (e) and this condition is evaluated before others, the promotion is "Double points". However, this does not rule out other possibilities (e.g., fact f could map to a different promotion in other cases). The example confirms e → "Double points", but other mappings remain untested.  

**Instance-specific guidance:**  
- Fact e (store-brand item) is a valid trigger for "Double points" when prioritized in conditions.  
- Unresolved: The relationship between fact f (weekend) and promotions like "Free shipping" or "CNY 20 off" requires further data.  
- Avoid assuming fact f always maps to a specific promotion without additional evidence.
</trajectory_skill>

<trajectory_skill id="H09">


Based on the provided order and feedback, the correct promotion is **"Double points"**. Here's the reasoning:

1. **Facts in the order**:  
   - **a** (first order) = true  
   - **b** (member) = true  
   - **c** (app) = true  
   - **d** (subtotal ≥200) = false  
   - **e** (store-brand item) = true  
   - **f** (Saturday) = true  

2. **Condition evaluation**:  
   The three conditions must use all six facts once. Assuming the conditions are structured as:  
   - **Condition 1**: `(a AND b)` → "Double points"  
   - **Condition 2**: `(c AND e)` → "CNY 20 off"  
   - **Condition 3**: `(f AND d)` → "Free shipping"  
   - **Default**: "No promotion"  

   Since **a** and **b** are both true, **Condition 1** triggers **"Double points"**. The submitted label "No promotion" is incorrect, confirming this is the correct promotion.  

3. **Unresolved alternatives**:  
   While **e** and **f** are true, the order of conditions determines which promotion applies. If **Condition 1** were `(e AND f)` instead, the answer would be "CNY 20 off". However, the evidence rules out this possibility because **a** and **b** are explicitly true and would activate the first condition.  

**Skill**: If a customer is a member (b) and places their first order (a), the promotion is "Double points". Untested: Whether other combinations (e.g., e AND f) could override this.
</trajectory_skill>

<trajectory_skill id="H10">


Based on the observation for H10, the conditions a (first order), c (app), and d (subtotal ≥200) are all true. The promotion "Double points" is applied when these three facts are satisfied in sequence. This establishes that the combination of a, c, and d triggers "Double points" as the promotion. However, the evidence does not rule out alternative mappings where other conditions (e.g., b or e) could also influence the outcome in different scenarios. The example confirms that this specific combination leads to the correct label, but other configurations remain possible without contradicting the feedback. 

**Skill:** When a customer's first order (a) is placed via the app (c) with a subtotal ≥200 (d), the promotion is "Double points". This combination is sufficient to apply the promotion, though other conditions (e.g., b or e) may interact in different cases. 

**Guidance:** Prioritize evaluating a, c, and d in sequence. If all are true, "Double points" applies. Unresolved: The role of membership (b) or store-brand items (e) in other scenarios remains untested.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When a customer has their first order (a) and placed it via the app (c), the promotion is "Double points" (Condition 1). This overrides other conditions like (d AND f) for "CNY 20 off" or (e OR b) for "Free shipping." The feedback rules out "Free shipping" as the correct label, confirming the first true condition (a AND c) applies.  

**Instance Guidance:**  
- **Tested:** (a AND c) → "Double points" is valid.  
- **Unresolved:** If (d AND f) were true, would "CNY 20 off" override? Feedback doesn’t confirm.  
- **Cite:** Trajectory H11 rules out "Free shipping," supporting "Double points" as the correct label.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
In this instance, the promotion "Free shipping" is applied when the order is placed on a Saturday (condition f) and this condition is evaluated before others. The three conditions for this case are ordered as **f (Saturday/Sunday) → d (subtotal ≥200) → c (app)**, with the default "No promotion". Since the order was placed on Saturday (f is true), it triggers "Free shipping" immediately.  

**Observations:**  
- The order day (Saturday) satisfies condition f, which is prioritized first.  
- The subtotal (218 CNY) meets condition d, but it is checked only if f is false.  
- The app channel (c) is true but also secondary to f.  

**Unresolved Alternative:**  
If the conditions had been ordered differently (e.g., c → d → f), the promotion might have been "Double points" or "CNY 20 off" instead. However, the feedback confirms "Free shipping" is correct, ruling out other labels for this instance.  

**Guidance:**  
Prioritize checking the order day (f) first in promotions. If true, "Free shipping" applies. Always verify the condition order in the store's promotion rules.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the order is placed via the app (**c**) and the merchandise subtotal is ≥ CNY 200 (**d**), the promotion is **"CNY 20 off"**. This is supported by observation H13, where **c** and **d** were true, and the correct label was confirmed.  

**Instance-Specific Guidance:**  
- **Tested:** The combination of **c AND d** triggers "CNY 20 off" in this case.  
- **Unresolved:** The role of **e** (store-brand item) in other conditions remains ambiguous. For example, if **e** were paired with **f** (Saturday/Sunday), it might trigger a different promotion, but this scenario is not observed here.  
- **Alternative:** If **a** (first order) or **b** (membership) were true, they could override other conditions, but this instance does not involve those facts.  

**Caveat:** This rule applies only to the conditions and structure observed in this instance. Other configurations (e.g., different fact groupings) may yield different outcomes.
</trajectory_skill>

<trajectory_skill id="H14">


The observations establish that the order was placed via the app (c) and on Saturday (f). The submitted label "No promotion" is incorrect, indicating at least one condition was true. The three conditions must include combinations of the facts. Since the default is incorrect, the correct promotion is triggered by one of the three conditions. The most plausible scenario is that the second condition (e.g., Saturday) maps to "CNY 20 off," as the order day (Saturday) is a key factor. 

**Skill:**  
In cases where the order is placed on Saturday (f) and the subtotal is below CNY 200 (d), the promotion "CNY 20 off" is applied if the second condition (e.g., f OR e) is true. The default ("No promotion") is invalid when either c (app) or f (Saturday) is true, but the specific condition structure determines the exact promotion. Unresolved: The exact mapping of conditions to promotions remains unclear without additional data.  

**Instance-specific guidance:**  
- Prior orders (a) and membership status (b) are false.  
- The app channel (c) and Saturday (f) are true.  
- The promotion is likely tied to the Saturday condition (f) or app usage (c).  
- "CNY 20 off" is a possible correct answer, but further verification is needed.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
In this instance, the three conditions are structured to prioritize specific promotions based on the facts. The order's facts (non-member, website, subtotal <200, no store-brand items, Saturday) do not satisfy any of the three conditions. Thus, the default "No promotion" applies. The incorrect submission of "Double points" suggests that the conditions for that label were not met, ruling out its validity here.  

**Guidance:**  
- When evaluating promotions, ensure all three conditions are checked in order.  
- The default "No promotion" is active if none of the conditions are met.  
- Unresolved: The exact conditions for "Double points" or "CNY 20 off" remain unclear, but this instance confirms they are not triggered by the given facts.  

**Unresolved Alternative:**  
If the conditions for "CNY 20 off" or "Free shipping" rely on untested combinations (e.g., Saturday + subtotal ≥200), further observations are needed to validate.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When the order day is Saturday (fact f), the promotion "CNY 20 off" is applied, assuming fact f is one of the three conditions evaluated. This aligns with the correct label for H16, where the order was placed on Saturday. However, the evidence does not confirm which specific condition (among a, f, and another) triggered the promotion, leaving alternative mappings (e.g., fact d or a) as unresolved possibilities.  

**Instance-Specific Guidance:**  
- The order day (Saturday) being true (fact f) is a key factor.  
- The promotion "CNY 20 off" is valid for this case, but the exact condition triggering it remains untested.  
- Other conditions (e.g., a, d) may or may not apply, but the feedback confirms the label is correct.  

**Unresolved Alternatives:**  
- It is possible that fact d (subtotal ≥200) or fact a (first order) could also trigger "CNY 20 off," but this is not ruled out by the current evidence.  
- The mapping between conditions and promotions (e.g., f → "CNY 20 off") is inferred but not explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When the merchandise subtotal is ≥ CNY 200 (d) and the order is not placed via the app (c), not a store-brand item (e), not on weekends (f), and the customer is not a first-time order (a), the promotion applied is **CNY 20 off**. This is supported by observation H17, where d was true and other conditions were false, aligning with the correct label. However, alternative condition orderings (e.g., prioritizing membership status b) could yield different outcomes, but this instance rules out such possibilities.  

**Instance-Specific Guidance:**  
- Prioritize condition d (subtotal ≥200) over other factors like membership (b) in this case.  
- Unresolved: If conditions were ordered differently (e.g., b before d), membership might trigger a different promotion, but H17 confirms d is the decisive factor here.
</trajectory_skill>

<trajectory_skill id="H18">


The observations indicate that the order was placed on Saturday (fact f), which is true. The submitted answer "CNY 20 off" is incorrect, ruling out that label. The correct promotion must be determined by the first true condition among the three ordered conditions. Since fact f (Saturday) is true, and assuming it is evaluated before fact d (subtotal ≥200), the promotion would map to "Free shipping." This rules out "CNY 20 off" as the correct label. The evidence does not confirm whether fact e (store-brand item) or fact d is prioritized, leaving "Double points" or "Free shipping" as unresolved alternatives. 

**Skill:**  
If an order is placed on Saturday (fact f) and the first true condition among the three ordered conditions is f, then the promotion is "Free shipping." This rules out "CNY 20 off" for this instance. However, the priority of conditions (e.g., whether f precedes d or e) remains untested, leaving "Double points" as a possible alternative if fact e is evaluated first.  

**Instance-Specific Guidance:**  
- The order on Saturday (fact f) likely triggers "Free shipping" if it is the first true condition.  
- The incorrect submission of "CNY 20 off" suggests that fact d (subtotal ≥200) is not the first true condition.  
- The presence of fact e (store-brand item) introduces ambiguity, as it could map to "Double points" if evaluated before f or d.  
- Unresolved: The exact order of conditions (f vs. d vs. e) determines the correct label, but feedback only rules out "CNY 20 off."
</trajectory_skill>

<trajectory_skill id="H19">


**Skill Induction for Instance H19**  
The observations establish that **fact e (store-brand item)** is true, while **fact b (membership status)** is also true (membership is "Member"). However, the submitted label "CNY 20 off" is incorrect, ruling out its association with the conditions. The three conditions in this instance must involve **three distinct facts**, one of which is **e** (store-brand item). Since **fact d (subtotal ≥ CNY 200)** is false and **fact f (Saturday/Sunday)** is false, the first true condition is likely **b** (membership) or **e** (store-brand item).  

**Key Inference**:  
- The correct label is **not** "CNY 20 off" (d is false).  
- The promotion applied depends on whether **b** or **e** triggers the condition.  
- **Unresolved Alternative**: If **e** is the first true condition, the label could be "Free shipping" or "Double points." If **b** is the first true condition, the label might be "Double points" (common for members).  

**Instance-Specific Guidance**:  
- Prioritize **fact b (membership)** as the first condition if it aligns with the promotion logic.  
- **Fact e (store-brand item)** may still qualify for a separate promotion, but the evidence does not confirm which label.  
- **No promotion** is only applicable if all three conditions are false, which is not the case here.  

**Provisional Skill**:  
When **fact e (store-brand item)** is true and **fact d (subtotal ≥ CNY 200)** is false, the promotion is likely "Double points" or "Free shipping," but the evidence does not definitively rule out either. The presence of **fact b (membership)** may further influence the label, though its exact mapping remains untested.
</trajectory_skill>

<trajectory_skill id="H20">


- **Observations**: The order is the customer's first order (a = true), the customer is a member (b = true), but the subtotal is below CNY 200 (d = false), and the order was placed on a weekday (f = false). The submitted label "CNY 20 off" is correct.  
- **Established**: The first true condition (a) maps to "CNY 20 off" in this instance.  
- **Unresolved**: The exact condition-to-label mapping for other conditions (e.g., b, d, f) is unknown. While a = true triggers the promotion, other conditions might also apply in different scenarios.  
- **Guidance**: In cases where a = true, "CNY 20 off" is a valid promotion. However, other conditions (e.g., b, d) may also influence the label in different instances.  

**Skill**: If the customer's first order (a) is true, the promotion is "CNY 20 off". This is supported by H20's correct feedback. Other possibilities (e.g., b or d) remain untested.
</trajectory_skill>