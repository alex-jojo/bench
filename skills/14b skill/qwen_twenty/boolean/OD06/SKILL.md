<trajectory_skill id="H01">


**Skill for Instance H01**  
If the order is placed via the app (`c`) **and** includes a store-brand item (`e`), then "Free shipping" applies. This is supported by trajectory H01, where both `c` and `e` were true, and the correct label was "Free shipping".  

**Unresolved Alternatives**  
- Other conditions (e.g., `a` with `d`, or `b` with `f`) are untested in this case and could map to other promotions.  
- The exact structure of the three conditions remains partially unknown, as only one condition was triggered here.  

**Instance-Specific Guidance**  
Prioritize checking for combinations of `c` (app) and `e` (store-brand item) first, as they directly map to "Free shipping" in this case.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the customer is a **Member** (b), has a merchandise subtotal of **≥ CNY 200** (d), and includes a **store-brand item** (e), then a promotion **other than "No promotion"** applies. This observation rules out "No promotion" as the correct label in such cases.  

**Supporting Trajectory ID:** H02 (incorrect submission of "No promotion" was ruled out).  

**Unresolved Alternatives:**  
- The exact condition (e.g., which of the three ordered conditions triggered the promotion) remains unspecified.  
- The specific promotion (e.g., "Double points" vs. "CNY 20 off" vs. "Free shipping") depends on the unobserved condition structure.  

**Instance-Specific Guidance:**  
When **b**, **d**, and **e** are all true, prioritize promotions other than "No promotion." Further testing is needed to determine which of the three conditions (e.g., b ∧ d, d ∧ e, etc.) applies.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the order is the customer's first (a), the merchandise subtotal is at least CNY 200 (d), and the order includes a store-brand item (e), then apply **"Free shipping"**.  

**Observations:**  
- In **H03**, the order met **a (true)**, **d (true)**, and **e (true)**, triggering the first condition and resulting in **"Free shipping"**.  
- The other facts (**b, c, f**) were false but not relevant to this condition.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving **b** or **f**) remain untested in this case.  
- The exact structure of the three ordered conditions is not fully determined, but this rule aligns with the observed outcome.  

**Future Guidance:**  
Check if **a**, **d**, and **e** are all true first. If so, apply **"Free shipping"**. Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04:**  
When the order is the customer's first (a=**true**), but membership is "Regular customer" (b=**false**), subtotal is <CNY 200 (d=**false**), no store-brand items (e=**false**), and placed on a weekday (f=**false**), **no promotion** applies. This confirms the default rule is triggered when all three conditions are false.  

**Unresolved Alternatives:**  
The specific conditions (e.g., which facts compose the three conditions) are not fully determined here. For example, the conditions could involve combinations like (a AND b), (c AND d), (e OR f), but this example only confirms that **none** of the three conditions were met. Other scenarios (e.g., a different combination of facts) might still apply in future cases.  

**Instance-Specific Guidance:**  
If a=**true**, c=**true**, and other facts are false, prioritize checking whether the conditions include (a AND b), (c AND d), or (e OR f). If all are false, default to **"No promotion"**.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
When a customer is a **Member** (b), places an order on **Saturday/Sunday** (f), and has a **merchandise subtotal ≥ CNY 200** (d), the promotion applied is **Free shipping**. This is inferred from the true facts (b, d, f) and the feedback ruling out "CNY 20 off". The combination of **d AND f** likely triggers "Free shipping" as the first applicable condition, overriding other possibilities.  

**Unresolved Alternatives**:  
- The exact condition order (e.g., whether **d AND f** precedes **b AND d**) remains uncertain.  
- No evidence rules out **Double points** (b AND f) or **CNY 20 off** (b AND d) as potential alternatives.  

**Cite**: Feedback for H05 confirms "CNY 20 off" is incorrect, supporting **Free shipping** as the correct label for this case.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
If the customer is a first-time order (a), a member (b), and the order includes a store-brand item (e), then apply **"Double points"**.  

**Observations**:  
- Trajectory H06 confirms that `a`, `b`, and `e` being true triggers **"Double points"**.  
- The order was placed on Saturday (`f`), but this fact is not part of the condition that activated the promotion here.  
- Other facts (`c` false, `d` false) are irrelevant to this case.  

**Unresolved Alternatives**:  
- It is unclear whether `f` (weekend order) could independently trigger another promotion (e.g., "Free shipping") in other scenarios.  
- The role of `c` (order channel) and `d` (subtotal) in other conditions remains untested here.  

**Instance-Specific Guidance**:  
Prioritize checking for the combination of `a`, `b`, and `e` first, as this directly maps to **"Double points"** in this case.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations from H07:**  
- `order_channel` = "App" (fact **c** is true)  
- `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 ≥ 200 (fact **d** is true)  
- These two facts likely trigger the first condition mapping to **"Free shipping"**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `order_day` or `product_brands`) remain untested in this case.  
- The exact structure of the three conditions and default is not fully determined, but this rule aligns with the feedback.  

**Instance-Specific Guidance:**  
Prioritize checking for **app + subtotal ≥ 200** first, as this combination directly maps to **"Free shipping"** in this instance.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the customer is a member (b) but lacks other required factors (e.g., app usage, store-brand items, weekend orders, or sufficient subtotal), no promotion applies.  

**Observations:**  
- **b (Member)** is true, but **c (app)**, **d (CNY 200+)**, **e (store-brand)**, and **f (weekend)** are all false.  
- The default "No promotion" was correct, confirming that none of the three ordered conditions were met.  

**Unresolved Alternatives:**  
- The three conditions might involve combinations like **(c AND e)**, **(d OR f)**, or **(b AND d)**, but this case rules out any condition requiring **c**, **d**, **e**, or **f**.  
- Trajectory H08 supports the rule: **Membership alone is insufficient** without additional triggers.  

**Future Guidance:**  
Check if the order meets any of the three conditions in sequence. If not, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill for Instance H09**  
- **Observations**: All six facts (a–f) are false in this case. The default label "No promotion" was correctly applied because none of the three conditions (which must have required at least one of these facts to be true) were met.  
- **Untested Possibility**: The exact logical structure of the three conditions (e.g., which facts they combine) remains unknown. For example, a condition might require `d AND e`, but this case cannot confirm or refute that.  
- **Evidence-Ruled-Out Possibility**: Any condition that depends on a true fact (e.g., `a`, `b`, `c`, `d`, `e`, or `f`) is definitively false here.  
- **Instance-Specific Guidance**: If future cases involve falsified facts (e.g., non-member, low subtotal, non-app channel), default to "No promotion" unless a condition explicitly combines other untested fact combinations (e.g., `f AND e`).  
- **Unresolved Alternatives**: The precise rules for the three conditions are unknown; this case only confirms the default applies when all facts are false.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
If the order was placed on **Saturday or Sunday (f = true)**, the promotion is **Free shipping**, regardless of other conditions. This overrides all other potential promotions.  

**Evidence**:  
- The order was placed on **Saturday (f = true)**.  
- The submitted label "Double points" was **incorrect**, confirming that **Free shipping** (Condition 3) takes precedence over other conditions.  

**Unresolved Alternatives**:  
- The exact structure of the first two conditions (e.g., whether "a and b and c" maps to "Double points" or another label) remains unclear. However, **f = true** definitively triggers **Free shipping** in this case.  

**Future Guidance**:  
Prioritize checking **f (weekend)** first. If true, apply **Free shipping** immediately. Otherwise, evaluate other conditions.  

**Supporting Trajectory ID**: H10.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill for Instance H11**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are true.  
  - `f` (Saturday) is true, but `d` (subtotal ≥200) and `e` (store-brand item) are false.  
  - The submitted label "Free shipping" was incorrect.  

- **Inferred Condition Order**:  
  1. **Condition 1**: `a AND b` → "Double points" (applies here, as both are true).  
  2. **Condition 2**: `d` → "Free shipping" (subtotal <200, so false).  
  3. **Condition 3**: `f` → "CNY 20 off" (Saturday, but overridden by Condition 1).  

- **Conclusion**:  
  When `a` and `b` are true, "Double points" is applied **before** evaluating other conditions. The presence of `f` (Saturday) does not trigger "CNY 20 off" if an earlier condition is met.  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to labels (e.g., whether `f` maps to "CNY 20 off" or another label) remains unconfirmed.  
  - The default label ("No promotion") is not triggered here due to Condition 1.  

**Future Guidance**:  
Prioritize `a AND b` for "Double points" in first-time Member orders, even if other conditions (e.g., weekend) are also true.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"**.  

**Observations:**  
- Trajectory H12 confirms that `d` (subtotal ≥ CNY 200) and `e` (store-brand item) together trigger "Free shipping".  
- Other facts (`a`, `b`, `c`, `f`) are not required for this condition.  

**Unresolved Alternatives:**  
- It is unclear whether `d` or `e` alone could also trigger "Free shipping" in other cases (not ruled out by this example).  
- The mapping of other facts to conditions (e.g., `a` + `b` for "Double points" or `c` + `f` for "CNY 20 off") remains untested.  

**Future Guidance:**  
Prioritize checking `d` and `e` for "Free shipping". If both are true, apply it immediately. Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When an order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item (conditions `d` and `e`), the promotion applied is **"CNY 20 off"**.  

**Observations:**  
- This order meets `d` (CNY 218 subtotal) and `e` (store-brand item), triggering the second condition.  
- The submitted "Free shipping" was incorrect because the order was placed on **Wednesday** (`f` is false), ruling out weekend-specific promotions.  
- The default promotion ("No promotion") is only used if **all three conditions** are false.  

**Unresolved Alternatives:**  
- The exact mapping of facts to conditions (e.g., which facts compose the three conditions) is not fully known, as only the outcome of this instance is observed.  
- Other conditions (e.g., `a`, `b`, `c`) might still be relevant in different scenarios but were not triggered here.  

**Instance-Specific Guidance:**  
For orders with `d` and `e` true, prioritize **"CNY 20 off"** over other promotions. Verify the order day (`f`) to avoid misapplying weekend-specific offers.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the order includes a store-brand item (e), a promotion applies regardless of other factors. This overrides the default "No promotion" even if other conditions (a, b, c, d, f) are false.  

**Observations:**  
- In H14, the only true fact is **e** ("Includes a store-brand item").  
- The submitted label "No promotion" was incorrect, confirming that **e** triggers a promotion.  
- Since all other facts (a, b, c, d, f) are false, the promotion linked to **e** is the first applicable condition.  

**Unresolved Alternatives:**  
- The specific promotion (e.g., "Double points," "CNY 20 off," or "Free shipping") tied to **e** remains unknown.  
- No evidence rules out other conditions using **e** in combination with other facts (e.g., "e AND f"), but **e** alone suffices here.  

**Instance-Specific Guidance:**  
Always prioritize **e** (store-brand item) as a standalone trigger for a promotion. Do not default to "No promotion" if **e** is true.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
- **Observations**:  
  - `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are **true**.  
  - `f` (weekend order) is **true**.  
  - `a` (first order) is **false** (prior orders = 2).  
  - `b` (membership = "Member") is **false** (status = "Regular customer").  
  - `c` (app channel) is **false** (channel = "Website").  

- **Condition Evaluation**:  
  - If the **first condition** checks `f` (weekend) → **"Free shipping"** applies (since `f` is true).  
  - The submitted label **"CNY 20 off"** would only apply if a later condition (e.g., `d AND e`) was triggered **after** the first condition failed.  

- **Conclusion**:  
  The correct promotion is **"Free shipping"** (triggered by `f`), not **"CNY 20 off"**. The error arose from assuming `d AND e` was the first applicable condition.  

- **Unresolved Alternatives**:  
  - The exact order of conditions is unknown. If the first condition were `d AND e`, the answer would be **"CNY 20 off"**, but feedback rules this out.  
  - Other condition orders (e.g., `d AND e` first, then `f`) are **not supported** by the feedback.  

**Instance-Specific Guidance**:  
Prioritize checking `f` (weekend) first, as it directly conflicts with the submitted answer. If `f` is true, **"Free shipping"** overrides other promotions.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill (Instance-specific):**  
When the customer is a *Member* (b) **and** the order includes a *store-brand item* (e), the applicable promotion is **"CNY 20 off"** (not "Double points"). This rules out the submitted label "Double points" for this case.  

**Supporting Evidence:**  
- Trajectory H16 confirms:  
  - `membership_status = "Member"` (b = true)  
  - `product_brands = "Includes a store-brand item"` (e = true)  
  - `order_day = "Saturday"` (f = true)  
- The submitted label "Double points" was incorrect, implying that the combination (b AND e) does **not** map to "Double points" but instead to another label (likely "CNY 20 off").  

**Unresolved Alternatives:**  
- The exact conditionals for "CNY 20 off" remain ambiguous (could involve `f` or other facts).  
- No evidence yet links (b AND e) to "Free shipping" or "No promotion".  

**Future Guidance:**  
For orders with **b AND e**, prioritize "CNY 20 off" over "Double points". If conditions involve `f` (weekend) or `d` (subtotal ≥ 200), reassess based on those.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (d), then "Free shipping" applies. This is supported by trajectory H17, where d was true (CNY 218), and the correct label was "Free shipping." Other conditions (a, b, c, e, f) were false in this case, so d was the first true condition.  

**Unresolved alternatives:**  
The exact structure of the three ordered conditions remains ambiguous. For example, d might be part of a compound condition (e.g., d AND a), or it might stand alone. Further observations are needed to confirm whether d alone is sufficient for "Free shipping" or if other facts are required.  

**Instance-specific guidance:**  
Prioritize checking the merchandise subtotal (d) first. If it meets the CNY 200 threshold, apply "Free shipping" unless contradicted by a higher-priority condition.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Future Cases**  
When a customer has a first order (a), is a Member (b), and placed the order via the app (c), the applicable promotion is **"Double points"** instead of "Free shipping". This overrides conditions that might otherwise trigger "Free shipping" (e.g., app + subtotal ≥ CNY 200).  

**Unresolved Alternatives**  
- It is unclear whether "CNY 20 off" or "No promotion" could apply in cases where none of the three conditions are met.  
- The exact structure of the three conditions remains partially ambiguous, as this example does not confirm which combinations of facts map to which promotions.  

**Supporting Trajectory ID**  
- H18 (incorrect submission of "Free shipping" when "Double points" was correct).
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the customer is a first-time order (a) and a member (b), apply **"Double points"**. This condition takes precedence over others. The submitted "CNY 20 off" was incorrect because the true condition (a AND b) maps to "Double points", not "CNY 20 off".  

**Observations:**  
- In H19, a (first order) and b (member) are true, triggering the first condition.  
- The other facts (c, e, f) are false, and d (subtotal ≥200) is true but irrelevant here.  
- The default ("No promotion") is not used.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition uses d) remains unclear, but a AND b → "Double points" is confirmed.  
- Other conditions (e.g., d → "Free shipping") or combinations may exist but are not tested here.  

**Instance-Specific Guidance:**  
Prioritize checking a AND b first. If true, apply "Double points" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the order was placed via the app **and** includes a store-brand item, then **"Free shipping"** applies.  

**Observations:**  
- **c (App)** and **e (store-brand item)** are both true in this case.  
- The submitted label **"Free shipping"** was confirmed correct, indicating this combination triggers that promotion.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving subtotal, membership, or order day) are not tested here.  
- The exact logic for other labels (e.g., "Double points" or "CNY 20 off") remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize checking for **c AND e** first in future cases, as this combination directly maps to **"Free shipping"** in this instance.
</trajectory_skill>