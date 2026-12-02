<trajectory_skill id="H01">


**Skill:**  
When the order is the customer's first (a), includes a store-brand item (e), and has a merchandise subtotal ≥ CNY 200 (d), the applicable promotion is **"CNY 20 off"** (Condition 1: a AND d). The presence of a store-brand item (e) does not trigger "Free shipping" in this instance, as the order was placed via Website (¬c) and not on a weekend (¬f).  

**Unresolved Alternatives:**  
- The exact conditions for "Free shipping" remain untested in this case (e.g., could require app channel (c) or weekend (f)).  
- The mapping of e to "Double points" or another label is not confirmed here.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **a AND d** for "CNY 20 off" when applicable. Avoid assuming "Free shipping" applies without verifying app channel (c) or weekend (f) requirements.  

**Supporting Trajectory ID:** H01 (feedback confirms "Free shipping" is incorrect for this input).
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Future Cases

**Observations:**  
- The customer's first order (`a = true`) is a critical fact that must be evaluated first.  
- Despite other conditions (`b`, `c`, `d`, `e`, `f`) being false, the presence of `a` alone could trigger a promotion if it is part of one of the three conditions.  

**Key Insight:**  
The submission of "No promotion" was incorrect because the first condition (likely involving `a`) was met. This indicates that **the store applies a promotion for first-time orders**, even if other criteria are unmet.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., which promotion corresponds to `a`) remains unclear.  
- The possibility that `a` is part of a compound condition (e.g., `a AND e`) is untested in this case.  

**Instance-Specific Guidance:**  
Always prioritize evaluating the first-order fact (`a`) first. If it is true, a promotion likely applies, even if other conditions are unmet.  

**Cited Trajectory ID:** H02
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill for Instance H03**  
If the customer is a **Member** (`b`) **and** the merchandise subtotal is at least CNY 200 (`d`), apply **"CNY 20 off"**.  

**Observations:**  
- In H03, `b` (Member) and `d` (subtotal ≥ 200) were both true, and the correct label was **"CNY 20 off"**.  
- Other facts (`e`, `c`, `f`) were not required for this condition to trigger.  

**Unresolved Alternatives:**  
- It is unclear whether `e` (store-brand item) or `c`/`f` (app or weekend) might have influenced other conditions. However, the feedback confirms that the first applicable condition was `b AND d`.  

**Instance-Specific Guidance:**  
Prioritize checking for `b AND d` first. If true, apply **"CNY 20 off"**. If not, proceed to evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
If the order was placed on **Saturday (f)**, the promotion is **"Free shipping"**, even if other conditions like **(b AND c)** are also true. This overrides the **"Double points"** promotion that was incorrectly assumed.  

**Observations:**  
- **f (Saturday)** is true in this case.  
- The submitted **"Double points"** was incorrect, indicating that the first applicable condition is **f** (not **b AND c**).  
- **b (Member)** and **c (App)** are true but do not override the **f** condition.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether **f** is evaluated before **b AND c**) remains unspecified.  
- No evidence rules out that **f** might be a secondary condition in other cases.  

**Instance-Specific Guidance:**  
Prioritize **Saturday (f)** as the first condition in the evaluation sequence for this instance. Avoid assuming **"Double points"** applies when **f** is true.  

**Supporting Trajectory ID:** H04
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for Instance H05**  
If the order was placed on **Saturday or Sunday (f)** *and* the **merchandise subtotal is ≥ CNY 200 (d)**, apply **"Free shipping"**.  

**Observations from H05**:  
- **f (Saturday)** and **d (218 CNY)** are both true → triggers "Free shipping".  
- Other facts (e.g., membership, first order, non-app channel) are irrelevant here.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., "CNY 20 off" via b AND d) but "Free shipping" was applied first.  
- The order of conditions is critical; this skill assumes **(f AND d)** is evaluated before other combinations.  

**Future Guidance**:  
Prioritize checking **weekend + subtotal ≥ 200** for "Free shipping" in similar cases.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Future Cases:**

- **Observations:**  
  When `a` (first order) is **true**, and the customer is a **Member** (`b`), and the order was placed via **App** (`c`), the promotion **"Double points"** is applied.  
  This is supported by trajectory **H06**, where all three conditions (`a`, `b`, `c`) were true, and the correct label was "Double points".  

- **Unresolved Alternatives:**  
  The exact structure of the three ordered conditions is unknown. It is unclear whether `a` alone, or a combination of `a` and `b`/`c`, triggered the promotion. Further data is needed to confirm if `a` is a standalone condition or part of a composite rule.  

- **Guidance:**  
  Prioritize `a` (first order) as a strong candidate for "Double points" unless contradicted by other explicit conditions. If `a` is false, evaluate subsequent conditions involving `b` (membership) or `c` (app) next.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
In this instance, the promotion conditions require **more than just a high merchandise subtotal** (fact d). Observations show that even though the subtotal was ≥ CNY 200 (fact d = true), **no promotion was applied** because other required conditions (e.g., membership status, product brands, or order channel) were not met. The correct label "No promotion" confirms that **fact d alone is insufficient** to trigger any promotion.  

**Unresolved alternatives:**  
- The three conditions could involve combinations like `(d AND e)`, `(b AND c)`, or `(a OR f)`, none of which are satisfied here.  
- The default "No promotion" applies when all three conditions are false, which aligns with the feedback.  

**Instance-specific guidance:**  
For future cases, check if **fact d (subtotal ≥ CNY 200)** is paired with other facts (e.g., store-brand items, membership, or weekend orders) in the conditions. If not, "No promotion" remains valid.  

**Supporting trajectory ID:** H07.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Future Cases:**

- **Observations:** In this case, the order was placed on a weekend (f = true), which triggered the promotion "Free shipping" before evaluating other conditions. Despite the customer being a first-time member (a = true, b = true), the promotion applied was **not** "Double points" but **Free shipping**.
- **Untested Possibility:** The exact mapping of conditions to labels (e.g., whether "Free shipping" is tied to weekends or other factors) remains partially untested, but this example confirms that **weekend orders (f)** take precedence over other conditions.
- **Evidence Rules Out:** The submission of "Double points" is invalid here because the **first applicable condition** (weekend order) overrides it.
- **Instance-Specific Guidance:** Always prioritize conditions in the given order. If **f** (weekend) is true, apply "Free shipping" immediately. If not, check subsequent conditions (e.g., a and b for "Double points").
- **Unresolved Alternatives:** It’s unclear if other conditions (e.g., a and b) could also map to "Double points" in other cases, but this example confirms **f** takes priority here.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Future Cases

**Observations:**
- The customer has a **first order** (a), is a **Member** (b), used the **App** (c), has a **subtotal ≥ CNY 200** (d), and includes a **store-brand item** (e). The order was placed on a **weekday** (f is false).
- The submitted label "No promotion" was **incorrect**, indicating at least one of the three conditions applies.

**Provisional Rule:**
- **Condition 1** (evaluated first) likely involves **a (first order) AND b (Member)** → triggers a promotion (e.g., "Double points").
- **Condition 2** might involve **c (App) AND d (subtotal ≥ 200)** → triggers another promotion (e.g., "CNY 20 off").
- **Condition 3** could involve **e (store-brand item) OR f (weekend)** → triggers "Free shipping" (e is true here).

**Unresolved Alternatives:**
- The exact mapping of conditions to labels is not confirmed (e.g., which condition corresponds to which promotion).
- The feedback only rules out "No promotion" for this case but does not specify the correct label.

**Instance-Specific Guidance:**
- If a customer is a **Member** with a **first order**, prioritize checking if **Condition 1** applies (e.g., "Double points").
- Confirm whether **store-brand items** or **app usage** trigger other promotions.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
If the customer's first order (`a = true`), the promotion is **"Double points"**.  

**Observations:**  
- In H10, `prior_completed_orders = 0` (fact `a` is true), and the correct promotion was **"Double points"**.  
- Other facts (e.g., `d = true` for subtotal ≥ CNY 200) are irrelevant here because the first condition (`a`) takes precedence.  

**Unresolved Alternatives:**  
- It is unclear whether `a` alone is sufficient for "Double points" or if other conditions (e.g., `a AND b`) might also apply. This example does not test combinations involving `b` or other facts.  

**Instance-Specific Guidance:**  
Prioritize fact `a` (first order) as the primary trigger for "Double points". Do not assume interactions with other facts unless explicitly tested.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill:**  
When an order is placed via the app (c) and on a weekend (f), the promotion applied is **"Double points"**. This is supported by trajectory **H11**, where both c and f were true, and the correct label was "Double points".  

**Observations:**  
- The conditions **c (App)** and **f (Weekend)** were true in this case, triggering the promotion.  
- Other facts (a, b, d, e) were false, ruling out their inclusion in the condition that applied here.  
- No other conditions or promotions were tested in this example, so alternative rules (e.g., involving other facts) remain possible.  

**Unresolved Alternatives:**  
- The exact order of the three conditions is unknown, so it’s unclear whether this rule is the first, second, or third condition.  
- Other combinations (e.g., c alone or f alone) might also trigger "Double points" in other cases.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the customer is a first-time orderer (`a`), a member (`b`), and placed the order via the app (`c`), apply **"Double points"**. This combination of facts (a, b, c) is sufficient to trigger the promotion regardless of other factors like subtotal or product brands.  

**Observations from H12:**  
- `a`, `b`, and `c` are all **true** in this case.  
- The order subtotal (`d`) and weekend placement (`f`) are **false**, but they are irrelevant here since the first condition is met.  
- The presence of a store-brand item (`e`) is **true** but does not override the first condition.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., involving `e` or `d`) might also trigger "Double points" in other cases. This example only confirms the priority of `a ∧ b ∧ c`.  
- No feedback contradicts the rule, but a single example cannot confirm exclusivity.  

**Instance-Specific Guidance:**  
For future cases, prioritize checking `a ∧ b ∧ c` first. If true, apply "Double points" immediately. Only evaluate other conditions if this combination is false.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill Induction for Instance H13**  
**Observations:**  
- The input includes all six facts (a: false, b: true, c: true, d: true, e: true, f: true).  
- The correct label was **"CNY 20 off"**, which matches the **merchandise subtotal ≥ CNY 200 (d)**.  

**Provisional Skill:**  
If the **merchandise subtotal before discounts and excluding shipping is ≥ CNY 200 (d)**, apply **"CNY 20 off"**. This is the first condition evaluated in this instance, overriding other true facts (e.g., b, c, e, f).  

**Unresolved Alternatives:**  
- The order of conditions is critical. If **(b AND c)** (member + app) had been the first condition, the label would have been **"Double points"** instead.  
- The role of **(e AND f)** (store-brand + weekend) remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize **d** (subtotal ≥ CNY 200) as the primary promotion trigger. If **d** is true, **"CNY 20 off"** applies, even if other conditions (e.g., b, c, e, f) are also true.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Future Cases in This Instance

**Observations:**  
- The order qualifies for **d** (subtotal ≥ CNY 200) and **e** (includes a store-brand item).  
- The submitted label "Double points" was incorrect, ruling out conditions that would trigger it (e.g., a + b, or b + c).  
- The correct promotion likely corresponds to **d AND e** (e.g., "Free shipping").  

**Untested Possibilities:**  
- No other conditions were validated (e.g., a + b, or b + c).  
- The default ("No promotion") is only used if all three conditions are false.  

**Conclusion:**  
If an order meets **d AND e**, apply **"Free shipping"**. Avoid assuming "Double points" applies unless **a + b** or **b + c** are explicitly true.  

**Cited Trajectory ID:** H14.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
When a customer has zero prior orders (a), is a "Member" (b), and placed the order via the app (c), **"Double points"** applies first, overriding other conditions like weekend orders (f) or subtotal thresholds (d).  

**Evidence**:  
- Trajectory H15 confirms a = true, b = true, c = true.  
- These facts satisfy a condition mapping to "Double points" (higher priority than f or d).  
- The submitted "CNY 20 off" (linked to f) was incorrect because the earlier condition (a ∧ b ∧ c) was met.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is not fully known, but the evidence rules out "CNY 20 off" as the first-applied promotion in this scenario.  
- Other conditions (e.g., d or f) may still apply if a, b, and c are false.  

**Future Guidance**:  
Prioritize checking for (a ∧ b ∧ c) first, as this combination likely triggers "Double points" regardless of other factors.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the customer's first order (a) is true, the promotion is **"Double points"**.  

**Observations:**  
- Trajectory H16 confirms that when `a = true` (first order), the promotion is **not** "No promotion" (submitted label was incorrect).  
- Other facts (b, f) being true do not override this condition, as the three conditions are evaluated in order.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") remains ambiguous without explicit rules.  
- Other combinations (e.g., `b AND e` or `f AND c`) could also trigger promotions, but are ruled out here due to false facts.  

**Instance-Specific Guidance:**  
For future cases where `a = true`, prioritize **"Double points"** over "No promotion". Verify if other conditions (e.g., `b AND e`) are triggered only if `a` is false.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (`d` is true), the promotion applied is **"Free shipping"**. This overrides other conditions, even if the customer is a member (`b`), placed the order via the app (`c`), or meets other criteria.  

**Observations from H17:**  
- `d` is true (subtotal = CNY 218).  
- The submitted label **"CNY 20 off"** is incorrect, confirming that `d` triggers **"Free shipping"** instead.  
- Other facts (e.g., `b`, `c`) are irrelevant here because the first true condition (`d`) takes precedence.  

**Unresolved Alternatives:**  
- The exact order of conditions is unknown, but `d` must be the first condition tested.  
- No evidence yet rules out other conditions (e.g., `b` and `c` together) being valid in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking `d` (subtotal ≥ CNY 200) first. If true, apply **"Free shipping"** regardless of other factors.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18:**

- **Observations:**  
  - The order qualifies for **a** (first order), **d** (subtotal ≥ CNY200), and **e** (store-brand item).  
  - The submitted label **"CNY 20 off"** was confirmed correct.  

- **Inferred Condition Logic:**  
  The promotion **"CNY 20 off"** applies when **a (first order) AND d (subtotal ≥ CNY200)** are true.  
  - **Supporting Trajectory ID:** H18.  
  - **Unresolved Alternatives:** Other combinations (e.g., **d AND e** or **f AND e**) could also trigger this promotion, but the evidence here confirms **a AND d** as sufficient.  

- **Future Guidance:**  
  If an order is the customer’s first (**a**) and has a subtotal ≥ CNY200 (**d**), apply **"CNY 20 off"**.  
  Avoid assuming **e** or **f** are required unless explicitly confirmed by additional evidence.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If an order includes a store-brand item (e) but the merchandise subtotal is below CNY 200 (¬d), the order was not placed on a weekend (¬f), and the customer is not a member (¬b), then **no promotion** applies. This case (H19) confirms that the presence of e alone is insufficient to trigger any promotion without additional qualifying conditions (e.g., d or f).  

**Unresolved Alternatives:**  
- It is unclear whether e could trigger a promotion if combined with other untested conditions (e.g., d or f).  
- The exact conditions for "Double points" or "CNY 20 off" remain unspecified.  

**Instance-Specific Guidance:**  
Focus on verifying if e is paired with d or f in future cases, as those combinations may override the default.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations:**  
- The order was placed via the app (c = true).  
- Merchandise subtotal is CNY 218 (d = true).  
- These two facts together satisfy the first condition, which maps to "Free shipping" (not "Double points" as submitted).  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether "Free shipping" or "CNY 20 off" applies for store-brand items or weekend orders) remains unspecified.  
- Trajectory ID H20 confirms that "Double points" is incorrect when c and d are true.  

**Instance-Specific Guidance:**  
Prioritize conditions combining **order channel** (c) and **subtotal** (d) for "Free shipping" over standalone facts like app usage (c) or weekend orders (f).
</trajectory_skill>