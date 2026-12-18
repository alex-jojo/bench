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

<trajectory_skill id="H17">


**Skill:**  
When the merchandise subtotal is ≥ CNY 200 (d) and the order is not placed via the app (c), not a store-brand item (e), not on weekends (f), and the customer is not a first-time order (a), the promotion applied is **CNY 20 off**. This is supported by observation H17, where d was true and other conditions were false, aligning with the correct label. However, alternative condition orderings (e.g., prioritizing membership status b) could yield different outcomes, but this instance rules out such possibilities.  

**Instance-Specific Guidance:**  
- Prioritize condition d (subtotal ≥200) over other factors like membership (b) in this case.  
- Unresolved: If conditions were ordered differently (e.g., b before d), membership might trigger a different promotion, but H17 confirms d is the decisive factor here.
</trajectory_skill>