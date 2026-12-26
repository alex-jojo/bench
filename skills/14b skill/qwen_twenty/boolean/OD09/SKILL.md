<trajectory_skill id="H01">


**Skill for Future Cases:**

- **Observations:** In this instance, the customer is a Member (b), placed the order via the app (c), and has a subtotal ≥ CNY 200 (d) with a store-brand item (e) on a Saturday (f). The first condition (b AND c) is true, triggering "Double points" before other conditions are evaluated.  
- **Untested Possibility:** The exact structure of the three conditions is not fully confirmed, but the feedback rules out "CNY 20 off" as the correct label here.  
- **Evidence Rules Out:** The submission "CNY 20 off" is invalid because the earlier condition (b AND c) was true, overriding it.  
- **Unresolved Alternatives:** Without explicit condition definitions, alternative mappings (e.g., d AND e → "CNY 20 off") remain possible, but the feedback confirms "Double points" is correct here.  

**Instance-Specific Guidance:** Prioritize conditions that combine membership (b) and app usage (c) first, as they trigger "Double points" in this case.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
Double points requires membership (b) and other conditions. Since this order has membership status "Regular customer" (b = false), "Double points" does not apply. The true promotion depends on other conditions (e.g., c and d may trigger "CNY 20 off" or "Free shipping" if applicable).  

**Evidence:**  
- This order has a = true, c = true, d = true, but b = false (membership is "Regular customer").  
- Feedback confirms "Double points" is incorrect, ruling out conditions requiring b.  
- Unresolved: The correct promotion (e.g., "CNY 20 off" or "Free shipping") depends on untested combinations of c, d, and other facts.  

**Trajectory ID:** H02
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
- **Observations**:  
  - `a` (first order) and `d` (subtotal ≥ CNY 200) are **true**.  
  - `b` (membership is "Member") is **false** (customer is a "Regular customer").  
  - `e` (store-brand item) and `f` (weekend order) are **true**, but `c` (app channel) is also **true**.  

- **Inferred Conditions**:  
  - A condition likely maps `a AND d` → **CNY 20 off** (not "Free shipping").  
  - The submitted "Free shipping" was incorrect because the promotion for it (e.g., `e AND f`) may require **additional criteria** (e.g., `b` being true), which is **false** here.  

- **Unresolved Alternatives**:  
  - The exact structure of the three conditions remains ambiguous. For example, `c AND e` (app + store-brand) could trigger **CNY 20 off**, or `f` (weekend) could trigger **Free shipping** if `b` were true.  

- **Guidance for Future Cases**:  
  - If `a` and `d` are true, prioritize **CNY 20 off** over "Free shipping" unless `b` is true.  
  - Verify if "Free shipping" requires `b` (membership) or other untested criteria.  

**Example**:  
In H03, `a AND d` (first order + subtotal ≥ 200) → **CNY 20 off** (not "Free shipping"). The submitted "Free shipping" was incorrect because its conditions (e.g., `e AND f` without `b`) may not fully apply.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04**  
When a customer is a first-time order (a) **and** a member (b), **and** the order was placed on a weekend (f), **even if** the subtotal is below CNY 200 (d) or the order was placed via Website (c) **and** no store-brand items (e), **at least one promotion condition is likely triggered**. This rules out "No promotion" as the correct label. The observed facts (a, b, f) suggest a promotion such as "Double points" (if a AND b) or "CNY 20 off" (if b AND f) may apply. Unresolved: Which specific condition (a+b, b+f, or others) is prioritized in the rule set?  

**Trajectory ID:** H04  
**Key Insight:** The presence of multiple true facts (a, b, f) overrides the false ones (c, d, e) for promotion eligibility.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
When a customer is a first-time order (a), a member (b), and placed the order via the app (c), a promotion applies. This overrides the default "No promotion" label.  

**Observations:**  
- All three facts **a**, **b**, and **c** are true in this case.  
- The submitted label "No promotion" is incorrect, confirming that one of the three conditions must be triggered by these facts.  
- The other facts (**d**, **e**, **f**) are false, so they do not influence the outcome.  

**Unresolved Alternatives:**  
- The exact promotion (e.g., "Double points," "CNY 20 off," or "Free shipping") cannot be determined from this single observation.  
- The order of the three conditions is unknown, so which specific promotion applies remains ambiguous.  

**Future Guidance:**  
For future cases where **a**, **b**, and **c** are true, apply a promotion (not "No promotion"). If multiple promotions are possible, prioritize based on the condition order.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
When the order is placed via the app (`c = true`) and includes a store-brand item (`e = true`), the promotion is **"Double points"**. This combination of facts satisfies the first condition in the evaluation order. Other facts (e.g., `a`, `b`, `d`, `f`) are irrelevant here because they are false.  

**Unresolved alternatives:**  
- The exact structure of the three conditions is not fully determined (e.g., whether `c AND e` is the first condition or if other combinations could also trigger "Double points").  
- No evidence yet rules out other conditions (e.g., a condition involving `d` or `f`) from being valid in different scenarios.  

**Instance-specific guidance:**  
Prioritize checking for `c` (app) and `e` (store-brand item) first, as their truth in this case directly maps to "Double points." Avoid assuming other conditions are invalid without further data.  

**Supporting trajectory ID:** H06.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the order was placed via Website (¬c) and the subtotal ≥ CNY 200 (d), but the order is not on weekend (¬f) and includes no store-brand items (¬e), then "Free shipping" does not apply. The correct promotion is "No promotion" when none of the conditions (a, b, c, d, e, f) trigger a promotion. Trajectory H07 confirms that "Free shipping" is invalid here.  

**Unresolved Alternatives:**  
The exact conditions for "Free shipping" remain ambiguous (e.g., whether it requires app placement [c] or other factors). Other promotions (e.g., "Double points" or "CNY 20 off") could still apply under different condition mappings not tested here.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
When the merchandise subtotal is at least CNY 200 **and** the order was placed on a weekend (Saturday/Sunday), the promotion applied is **"CNY 20 off"**.  

**Supporting Observations**  
- Trajectory H08 confirms this: `d` (subtotal ≥ 200) and `f` (Saturday) are both true, and the correct label was "CNY 20 off".  
- Other facts (`b`, `c`, `e`) are not part of this condition, as each fact is used exactly once across the three conditions.  

**Unresolved Alternatives**  
- The exact grouping of facts into the three conditions is unknown. For example, `b` (Member) and `c` (App) might map to another promotion (e.g., "Double points"), but this remains untested in this case.  
- The default promotion ("No promotion") is only used if none of the three conditions are met.  

**Future Guidance**  
For orders with `d` and `f` true, apply **"CNY 20 off"**. For other combinations, evaluate the remaining conditions based on fact groupings.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the customer is a "Member" (b) **and** the merchandise subtotal is at least CNY 200 (d), apply **"Double points"**. This is supported by trajectory **H09**, where both conditions were true, and the correct label was "Double points." Other facts (e.g., store-brand item or order day) are irrelevant here because the first condition (b AND d) is satisfied. Unresolved: Whether other combinations (e.g., e + f) might also trigger "Double points" in different scenarios.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
If the order is placed via the app **and** the merchandise subtotal is ≥ CNY 200, the promotion is **"Double points"**.  

**Supporting Observations**:  
- **c (App)** and **d (Subtotal ≥ 200)** are true in this case, triggering the condition that maps to "Double points".  
- Other conditions (e.g., **a**, **b**, **e**, **f**) are false, ruling out alternative promotions.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is inferred (e.g., `c AND d` → "Double points"), but other combinations (e.g., `c OR d`) could also produce the same result.  
- No evidence confirms whether **f (weekend)** or other facts influence the default case.  

**Future Guidance**:  
Prioritize checking **order channel** and **subtotal** first for "Double points". If both are true, apply the promotion. Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill for Instance H11**  
If the customer is a **Member** (b) and the **merchandise subtotal is ≥ CNY 200** (d), then **"Double points"** applies.  

**Observations from H11**:  
- **b (Member)** is true.  
- **d (subtotal ≥ 200)** is true (218 CNY).  
- Other facts (a, c, e, f) are false.  

**Untested possibilities**:  
- Whether **"Double points"** could also apply under other combinations (e.g., with **a** or **f**).  
- Whether **"CNY 20 off"** or **"Free shipping"** might apply under different conditions not tested here.  

**Evidence rules out**:  
- **"No promotion"** (since b and d are true, triggering a promotion).  
- **"Free shipping"** or **"CNY 20 off"** unless their conditions (not tested here) are met.  

**Instance-specific guidance**:  
Prioritize **b AND d** for **"Double points"**. Verify if other promotions require **e** (store-brand item) or **f** (weekend order).
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance H12

**Observation**:  
The customer is a **Member** (fact `b` is true), but **no other conditions** (a, c, d, e, f) are met. The submitted label **"CNY 20 off"** was **incorrect**, confirming it does **not** apply in this scenario.

**Inference**:  
- **"Double points"** is likely the correct label here, as it is the only promotion tied to **membership status** (`b`).  
- The feedback rules out **"CNY 20 off"** as a valid option when `b` is true but `d` (subtotal ≥ CNY 200) is false.  
- This suggests that **membership alone** (without other conditions) triggers **"Double points"**, not **"CNY 20 off"**.

**Unresolved Alternatives**:  
- The exact conditions for **"CNY 20 off"** (e.g., whether it requires `d` alone or `d` + `c`) remain untested.  
- The role of `e` (store-brand items) or `f` (weekend orders) in other promotions is not yet confirmed.  

**Instance-Specific Guidance**:  
- If **`b`** is true and **no other conditions** are met, prioritize **"Double points"**.  
- Avoid assuming **"CNY 20 off"** applies unless **`d`** is explicitly true.  

**Supporting Trajectory ID**: H12.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for Instance H13**  
If the customer is a first-time order (a), a member (b), and placed the order on a weekend (f), then apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms this rule: `a` (prior orders = 0), `b` (Member), and `f` (Saturday) triggered "CNY 20 off".  
- Other facts (`c`, `d`, `e`) are irrelevant here (e.g., `d` is false, `e` is true but not part of this condition).  

**Unresolved Alternatives:**  
- The exact condition structure (e.g., whether `a AND b AND f` is the first condition) is inferred from this single case. Other combinations (e.g., `b AND e AND f`) remain untested.  
- No evidence yet links `e` (store-brand item) to promotions in this instance.  

**Instance-Specific Guidance:**  
Prioritize checking `a`, `b`, and `f` first for "CNY 20 off" in future cases. If all three are true, apply this promotion.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14**  
If the customer is a **Member** (`b`) **and** the merchandise subtotal is **≥ CNY 200** (`d`), apply **"CNY 20 off"**.  

- **Supported by**: Trajectory H14 (facts `b` and `d` were true, and "CNY 20 off" was confirmed correct).  
- **Untested possibilities**: Whether `e` (store-brand item) or `f` (weekend order) could trigger "Free shipping" in other cases (e.g., if `b` and `d` were false).  
- **Ruled out**: Conditions relying on `a` (prior orders) or `c` (app channel) are irrelevant here, as they were false.  
- **Future guidance**: Prioritize checking `b` and `d` first. If both are true, apply "CNY 20 off" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
When the order is the customer's first (a), placed via the app (c), and includes a store-brand item (e), the promotion is **"Double points"**. The submitted label "Free shipping" is incorrect here because the conditions triggering "Free shipping" (e.g., subtotal ≥ CNY 200 or weekend orders) are not met.  

**Untested Possibilities**:  
- Other combinations of facts (e.g., a + d + f) may trigger different promotions, but these are not confirmed by this observation.  

**Evidence Rules Out**:  
- "Free shipping" being triggered by (c + e) alone, as the correct label here is "Double points" under the same facts.  

**Supporting Trajectory IDs**: H15 (feedback confirms "Free shipping" is incorrect).
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Instance H16**  
When the merchandise subtotal is at least CNY 200 (`d` is true), apply **"CNY 20 off"**.  

**Observations**:  
- In H16, `d` (subtotal ≥ CNY 200) was true, and the correct promotion was **"CNY 20 off"**.  
- Other facts (`e`, `f`) were also true, but since conditions are evaluated in order, the first true condition (`d`) determined the promotion.  

**Unresolved Alternatives**:  
- It’s unclear if `d` alone is sufficient or if combinations like `d AND e` or `d AND f` are required. This example only confirms `d` triggers "CNY 20 off" but does not rule out other possibilities.  

**Instance-Specific Guidance**:  
Prioritize checking `d` first. If true, apply "CNY 20 off" unless overridden by a higher-priority condition.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When a customer is a *Member* and placed the order through the *App* (facts **b** and **c**), the promotion **"Double points"** applies. This is supported by trajectory **H17**, where these facts were true but the submission of "No promotion" was marked incorrect. Other conditions (e.g., subtotal ≥ CNY200 with a store-brand item) may trigger different promotions, but the first met condition takes precedence.  

**Unresolved alternatives:**  
The exact structure of the three conditions is not fully determined, but the evidence rules out "No promotion" when **b** and **c** are true. Alternative promotions (e.g., "CNY 20 off") depend on untested condition orders.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the customer is a **Member**, placed the order via the **App**, and the order was on a **Saturday/Sunday**, apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory **H18** confirms that **b (Member)**, **c (App)**, and **f (Saturday)** being true triggers **"CNY 20 off"**.  
- The **merchandise subtotal (d)** and **first-order status (a)** were also true but did not override this condition.  
- **e (store-brand item)** was false, so it did not affect the outcome.  

**Unresolved Alternatives:**  
- It is unclear whether **"CNY 20 off"** depends on **d (subtotal ≥ CNY 200)** or if other combinations (e.g., **a + d**) could also trigger it.  
- The role of **a (first order)** and **d (subtotal)** in other conditions remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking for **b + c + f** first, as this combination was confirmed to apply **"CNY 20 off"** in this case.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill Induction for Instance H19**  
**Observation**: When the merchandise subtotal is ≥ CNY 200 (`d` is true), and no higher-priority conditions apply, the promotion is "Double points".  

**Supporting Evidence**:  
- In H19, only `d` (subtotal ≥ 200) is true. The submitted label "Double points" was confirmed correct, implying that `d` alone triggered this promotion.  
- Other facts (`a`, `b`, `c`, `e`, `f`) are false, ruling out conditions that might involve them.  

**Unresolved Alternatives**:  
- The exact priority of conditions (e.g., whether `d` is Condition 1) is inferred but not explicitly confirmed.  
- No evidence yet rules out other combinations (e.g., `d` AND `e` might trigger a different promotion).  

**Instance-Specific Guidance**:  
- If `d` is true and no higher-priority conditions are met, apply "Double points".  
- Verify if other conditions (e.g., `e` or `f`) might override this in future cases.  

**Trajectory IDs**: H19 (correct submission).
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill for Instance H20**  
When the customer is a first-time order (a) and a member (b), the promotion is "Double points" rather than "CNY 20 off". This overrides other conditions (e.g., app usage, subtotal ≥ CNY 200) because conditions are evaluated in order.  

**Observations:**  
- All six facts (a–f) are true in this case.  
- The submitted label "CNY 20 off" was incorrect, confirming that the first true condition (likely a AND b) maps to "Double points".  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unknown, but this trajectory rules out "CNY 20 off" as the correct label when a and b are true.  
- Other conditions (e.g., involving c, d, e, or f) may still apply in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking for a (first order) and b (member status) first, as their combination triggers "Double points" and invalidates "CNY 20 off" in this context.
</trajectory_skill>