<trajectory_skill id="H01">


**Skill Induction for Instance H01**  
**Observations:**  
- The order includes a store-brand item (`e = true`) and was placed on a weekend (`f = true`).  
- The customer is a Member (`b = true`), used the app (`c = true`), and met the subtotal threshold (`d = true`).  

**Condition Logic:**  
The first applicable condition is **`e AND f`** (store-brand item + weekend order), which triggers **"Free shipping"**. This overrides other conditions (e.g., `b AND d` for "CNY 20 off") because conditions are evaluated in order.  

**Untested Possibilities:**  
- Whether `b AND d` (Membership + subtotal ≥200) maps to "CNY 20 off" or another label.  
- Whether `c AND d` (app + subtotal ≥200) maps to "Double points" or another label.  

**Evidence Rules Out:**  
- The assumption that `b AND d` alone determines "CNY 20 off" (since the correct label here is "Free shipping").  

**Future Guidance:**  
Prioritize checking for **`e AND f`** (store-brand item + weekend) first, as it triggers "Free shipping" and supersedes other promotions. If this condition is false, evaluate subsequent conditions.  

**Unresolved Alternatives:**  
- The exact mapping of remaining facts (`b`, `c`, `d`) to the other two conditions and labels.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02**  
If the order includes a store-brand item **and** was placed on a weekend, apply **"CNY 20 off"**.  

- **Observations**:  
  - Fact **e** (store-brand item) and **f** (Saturday) are both **true** in this case.  
  - The submitted label **"CNY 20 off"** was confirmed correct, aligning with this rule.  
  - Other conditions (e.g., `a AND d` for "Double points") are **false** due to `d = 86 < 200`.  

- **Unresolved Alternatives**:  
  - The exact structure of the three conditions is inferred from this single example.  
  - Future cases must verify if other combinations (e.g., `a AND e` or `b AND c`) override this rule.  

- **Supporting Trajectory**:  
  - **H02**: Confirms `e AND f` → "CNY 20 off".  

**Guidance**: Prioritize checking for **store-brand items + weekend orders** first. If false, evaluate other conditions in sequence.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
When an order is placed via the app (c) and the merchandise subtotal is at least CNY 200 (d), the promotion applied is **"Free shipping"**. This condition takes precedence over others, as it is evaluated first. The submission of **"CNY 20 off"** was incorrect because the first applicable condition (app + subtotal ≥ 200) triggered **"Free shipping"** instead.  

**Observations:**  
- All six facts (a, b, c, d, e, f) are true in this case.  
- The correct promotion is determined by the first condition that evaluates to true.  
- The conditions likely prioritize **(c AND d)** → "Free shipping" over **(e AND f)** → "CNY 20 off" or **(a AND b)** → "Double points".  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether "Double points" or "Free shipping" is prioritized) is not fully determined, but "Free shipping" is confirmed as the correct label here.  
- The default ("No promotion") is not applicable, as all conditions are true.  

**Instance-Specific Guidance:**  
- For future cases where **(c AND d)** is true, apply **"Free shipping"** immediately, as this condition is evaluated first.  
- If **"CNY 20 off"** is submitted, verify whether **(e AND f)** is the first true condition (unlikely in this case).
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04**  
If the customer is a **Member** (b) **and** the merchandise subtotal is ≥CNY 200 (d), apply **Double points**.  

**Observations from H04**:  
- Confirmed that **b (Member)** and **d (subtotal ≥200)** are sufficient to trigger "Double points" (correct submission).  
- Other facts (e: store-brand item, f: weekend order) are true but irrelevant here, as the first condition (b AND d) was met.  

**Unresolved Alternatives**:  
- Cannot confirm if **e (store-brand)** or **f (weekend)** alone or in combination with other facts could trigger different promotions (e.g., CNY 20 off). These remain untested in this case.  

**Instance-Specific Guidance**:  
Prioritize **b AND d** for "Double points" when both are true. If not, evaluate subsequent conditions (e.g., e AND f for CNY 20 off).
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05:**

- **Observation:** When the merchandise subtotal is ≥ CNY 200 (fact **d**), the promotion "CNY 20 off" applies.  
- **Supporting Trajectory ID:** H05 (confirmed correct submission).  
- **Untested Possibilities:** Other combinations (e.g., store-brand items + weekend orders, or first-order/member scenarios) may trigger different promotions but are not ruled out here.  
- **Instance-Specific Guidance:** Prioritize checking fact **d** (subtotal ≥ CNY 200) first, as it directly maps to "CNY 20 off" in this case.  

**Alternative Explanations:**  
- If fact **d** were false, other conditions (e.g., involving **e** and **f** for free shipping, or **a** and **b** for double points) might apply.  
- However, the evidence here confirms **d** as the sole active condition.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Future Cases  
**Observation**: When all six facts (a–f) are false, the default promotion "No promotion" applies.  

**Supporting Trajectory**:  
- In H06, all facts were false (prior orders > 0, non-member, website order, subtotal < CNY 200, third-party brands, weekday). The submitted "Free shipping" was incorrect, confirming the default "No promotion" is correct here.  

**Unresolved Alternatives**:  
- The exact conditions for "Free shipping" (or other promotions) are not fully specified, so alternative rules cannot be ruled out without more data.  

**Instance-Specific Guidance**:  
- If all six facts are false, always default to "No promotion".  
- Verify whether any conditions (e.g., subtotal ≥ CNY 200, weekend order, store-brand items) are met before applying non-default promotions.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
- **Observations**:  
  - `a` (first order) and `e` (store-brand item) are both **true**.  
  - `b` (member) and `f` (weekend order) are also **true**, but **a AND e** takes precedence in the condition order.  
  - `d` (subtotal ≥ 200) is **false** (only 86 CNY).  

- **Provisional Rule**:  
  The first applicable condition is **(a AND e)** → **"Double points"**. The submission of **"CNY 20 off"** (likely based on **b AND f**) is invalid because **a AND e** is evaluated first.  

- **Unresolved Alternatives**:  
  - The exact condition order is unknown, but **a AND e** must precede **b AND f** in this instance.  
  - No evidence yet confirms whether **b AND f** maps to **"CNY 20 off"** or another label.  

**Guidance for Future Cases**:  
If `a` and `e` are true, prioritize **"Double points"** over other promotions. Verify condition order explicitly if conflicting rules arise.  

**Cited Trajectory**: H07 (incorrect submission of "CNY 20 off" when "Double points" was correct).
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the customer is a **Member** (fact `b`), apply **"Double points"**.  

**Observations:**  
- The correct promotion was **"Double points"** for this order.  
- The customer had **membership status "Member"** (fact `b` is true).  
- Other facts (e.g., store-brand item `e`, weekend order `f`) were also true, but the promotion was triggered by the **first true condition**, which must have been **`b`** (since it is the only fact directly linked to "Double points" in this context).  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `e AND f`, or `b AND e`) could also trigger "Double points" in other cases.  
- The exact structure of the three conditions remains unspecified, but the evidence **rules out** the default ("No promotion") and promotions tied to false facts (e.g., `a`, `c`, `d`).  

**Instance-Specific Guidance:**  
Prioritize **`b`** (membership status) as the first condition when evaluating promotions. If true, apply **"Double points"** immediately.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H09 confirms `e` (store-brand item) and `f` (Saturday) are true.  
- The submitted label "No promotion" was incorrect because the third condition (e AND f) is satisfied, overriding the default.  

**Unresolved Alternatives:**  
- The first two conditions (e.g., a AND b, or c AND d) are untested in this case but could map to other promotions.  
- No evidence rules out other condition combinations (e.g., a OR b OR c) from being valid.  

**Future Guidance:** Prioritize checking for `e` and `f` first, as they directly trigger "Free shipping" when true.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
When a customer has no prior completed orders (a), is a member (b), and placed the order via the app (c), the promotion is **"Double points"**. This combination of facts (a, b, c) triggers the first condition, overriding other possibilities.  

**Observations:**  
- Trajectory H10 confirms that the first condition (a, b, c) maps to "Double points."  
- Other facts (d, e) and the default ("No promotion") are not tested here but remain viable in other scenarios.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully determined (e.g., whether "a AND b" or "a AND b AND c" is the trigger).  
- The role of the app channel (c) in the promotion is confirmed here but could interact differently with other conditions in other cases.  

**Instance-Specific Guidance:**  
Prioritize checking for the combination of a (first order), b (member), and c (app) first. If true, apply "Double points" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When the customer's first order (a) and merchandise subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"**, not "Free shipping". This overrides other conditions like app placement (c) and weekend order (f), even if they are true.  

**Observations:**  
- a (first order) and d (subtotal ≥200) are true.  
- The correct promotion is **"CNY 20 off"**, not "Free shipping" (as submitted).  
- Conditions must prioritize **a AND d** over combinations like c AND f.  

**Unresolved Alternatives:**  
- The exact grouping of facts into conditions remains partially ambiguous, but a AND d is confirmed to trigger "CNY 20 off" in this case.  

**Trajectory Support:**  
- Feedback from **H11** rules out "Free shipping" when a and d are true.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the order includes a store-brand item (`e`), apply **"CNY 20 off"**. Otherwise, if the order subtotal is ≥ CNY 200 **and** placed on a weekend (`d` AND `f`), apply **"Free shipping"**. If neither applies, check for other conditions (e.g., app order + membership). Default to **"No promotion"** if all fail.  

**Observations from H12:**  
- `e` is false (third-party brands only), so "CNY 20 off" is ruled out.  
- `d` (subtotal ≥ 200) and `f` (Saturday) are both true → triggers **"Free shipping"**.  
- `c` (app order) is true but not part of the condition that applied here.  

**Unresolved Alternatives:**  
- The structure of the three conditions is not fully confirmed (e.g., whether `c` or `a`/`b` are part of other conditions).  
- The default promotion remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize checking for `e` (store-brand item) first. If false, verify `d` AND `f` for "Free shipping". Avoid assuming `c` (app order) affects this condition unless explicitly tied to another rule.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for Instance H13**  
If the order was placed via the app **AND** the merchandise subtotal is ≥ CNY 200, apply **"CNY 20 off"**.  

**Observations:**  
- **True facts:** c (app), d (subtotal ≥ 200), e (store-brand item).  
- **False facts:** a (prior orders = 2), b (membership = "Regular customer"), f (order day = Wednesday).  

**Key Inference:**  
The correct promotion ("CNY 20 off") was triggered by **c AND d** (app + subtotal ≥ 200). Other conditions (e.g., involving membership status or weekend orders) are not applicable here.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., e + d, or c + e) also trigger "CNY 20 off"? Not ruled out by this single example.  
- No evidence yet for "Double points" or "Free shipping" conditions.  

**Cite:** Trajectory H13 confirms the rule: **c AND d → "CNY 20 off"**.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14**  
If the customer is a **Member** (`b`) and placed the order via the **App** (`c`), the promotion is **"Double points"**. This overrides other factors like order day (`f`) or subtotal (`d`).  

**Evidence**:  
- `b` (Member) and `c` (App) are both true in this case.  
- The submitted label "No promotion" was incorrect, confirming that the first condition (likely `b AND c`) triggers "Double points".  
- Other facts (`f`, `a`, `d`, `e`) are irrelevant here due to the priority of the first condition.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is not fully known, but `b AND c` is confirmed to trigger "Double points" in this case.  
- Other conditions (e.g., involving `f` or `d`) remain untested but are not required for this instance.  

**Future Guidance**:  
Prioritize checking `b` (Membership) and `c` (App) first, as their combination directly maps to "Double points" when true.
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill for Instance H15**  
When a customer is a **Member** (b) and places an order on **Saturday or Sunday** (f), the promotion applied is **"CNY 20 off"**.  

**Observations from H15**:  
- The customer is a **Member** (b = true).  
- The order was placed on **Saturday** (f = true).  
- The submitted label **"Double points"** was incorrect, ruling out that promotion for this combination of facts.  

**Unresolved Alternatives**:  
- Other conditions (e.g., involving **d** or **e**) are untested here, as the subtotal (CNY 86) and product brands (third-party) do not meet their thresholds.  
- The **default** label ("No promotion") is not triggered, as at least one condition (b AND f) is true.  

**Instance-Specific Guidance**:  
- If **b AND f** are true, apply **"CNY 20 off"**.  
- Avoid assuming **"Double points"** applies unless other conditions (e.g., **a** or **c**) are met.  

**Supporting Trajectory**: H15 (incorrect submission of "Double points" confirms this rule).
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16**  
When a customer places their **first order (a)** on a **weekend (f)**, the promotion **"CNY 20 off"** applies. This is supported by the observation in H16, where the order was the customer's first (prior_completed_orders = 0) and placed on Saturday (order_day = "Saturday"), triggering the promotion despite other facts (e.g., "Regular customer" status, low subtotal, third-party brands) being false.  

**Unresolved Alternatives**  
- The exact combination of conditions (e.g., whether "a AND f" is the first condition) is inferred but not explicitly confirmed by the task definition.  
- Other promotions (e.g., "Double points" or "Free shipping") could theoretically apply under different condition mappings, but no evidence contradicts this conclusion here.  

**Instance-Specific Guidance**  
For future cases with **a = true** and **f = true**, prioritize **"CNY 20 off"** unless overridden by a higher-priority condition. Verify that other facts (e.g., membership, channel, subtotal) are not part of the first condition in this instance.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When the customer is a **Member** and the **merchandise subtotal is ≥ CNY 200**, the promotion applied is **"CNY 20 off"** (as seen in H17). This aligns with the observed facts in the example: membership status is "Member" (b = true), and subtotal is CNY 218 (d = true). Other facts (non-app channel, no store-brand items, weekday) are irrelevant here.  

**Unresolved Alternatives:**  
- It is unclear whether **"CNY 20 off"** takes precedence over other promotions (e.g., free shipping or double points) if multiple conditions are met.  
- The exact structure of the three ordered conditions is not fully determined, as only one condition (b AND d) is confirmed here.  

**Instance-Specific Guidance:**  
Prioritize checking **membership status** and **subtotal** first for "CNY 20 off." Avoid assuming other conditions (e.g., app usage, store-brand items) are required unless explicitly indicated.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
- **Observations**:  
  - `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true.  
  - `f` (weekend order) is also true.  
  - `a` (first order), `b` (Member), and `c` (app) are false.  

- **Inference**:  
  The correct promotion is **"Free shipping"** (triggered by `e` AND `f`), not **"CNY 20 off"**. The submitted label was incorrect because the condition for "CNY 20 off" (likely requiring `c` AND `d`) was not met (order via Website, not app).  

- **Unresolved Alternatives**:  
  The exact mapping of conditions to labels remains ambiguous without explicit rules. However, `e` AND `f` likely maps to "Free shipping," while `d` alone may not trigger any promotion unless paired with another fact.  

- **Guidance**:  
  For future cases, prioritize conditions combining `e` (store-brand item) and `f` (weekend) for "Free shipping," and verify if `c` (app) is required for "CNY 20 off."
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
- **Observations**:  
  - `b` (Member) and `e` (store-brand item) are **true**.  
  - `a` (first order), `c` (app), `d` (subtotal ≥200), `f` (weekend) are **false**.  
- **Condition Analysis**:  
  - If the first condition is `b AND e` → **true**, but the submitted label "CNY 20 off" was **incorrect**, ruling out this condition.  
  - If the first condition is `b AND d` (false) or `e AND (a OR f)` (false), the promotion defaults to **"No promotion"**.  
- **Unresolved**:  
  - The exact conditions for "CNY 20 off" remain ambiguous, but the feedback confirms it is not applicable here.  
- **Conclusion**:  
  **Default applies** → **"No promotion"**.  

**Future Guidance**:  
- If `b` and `e` are true but the promotion is not "CNY 20 off", prioritize checking other conditions (e.g., `d` or `f`) or the default.  
- Unresolved: Whether "CNY 20 off" requires additional facts (e.g., `d` or `c`) not present here.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the customer is a first-time order (a) **AND** is a "Member" (b), apply **"CNY 20 off"**.  

**Observations**:  
- Trajectory H20 confirms that `a` (prior orders = 0) and `b` (membership = "Member") trigger **"CNY 20 off"**.  
- Other facts (`c`, `d`, `e`, `f`) are false here, so no conflicting conditions apply.  

**Unresolved Alternatives**:  
- The structure of the three conditions is unknown beyond this case. For example, other combinations (e.g., `d` + `e` → "Free shipping") could exist but are not tested here.  

**Instance-Specific Guidance**:  
- Prioritize checking for `a` and `b` first, as they directly map to **"CNY 20 off"** in this case.  
- If `a` and `b` are false, evaluate other conditions (e.g., `d` + `e`, `f`) in order.
</trajectory_skill>