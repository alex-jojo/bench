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

<trajectory_skill id="H05">


Based on the observation where the merchandise subtotal (CNY 218) meets the threshold of ≥200 (fact **d**), the promotion "CNY 20 off" is applied. This confirms that **fact d** directly triggers the promotion. 

**Skill Induction:**  
When **merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200** (fact **d**) is true, the promotion "CNY 20 off" applies. Other conditions (e.g., membership status, order channel, or day of week) are irrelevant here.  

**Unresolved Alternative:**  
While the feedback confirms "CNY 20 off" as correct, the exact condition ordering (e.g., whether **d** is prioritized over other facts) remains implicit. However, the evidence rules out other promotions like "Free shipping" (which requires fact **f**) or "Double points" (which may depend on membership status, fact **b**).  

**Instance Guidance:**  
Prioritize checking **d** (subtotal ≥200) first, as it directly aligns with the observed promotion. Do not assume other conditions (e.g., app channel, store-brand items) apply unless explicitly stated.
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