<trajectory_skill id="H01">


**Skill for Instance H01**  
If the customer is a first-time orderer (`a`), a member (`b`), and placed the order via the app (`c`), then "Double points" applies. This is confirmed by trajectory H01, where all three facts (`a`, `b`, `c`) were true, and the correct label was "Double points". Other conditions (e.g., involving `d`, `e`, or `f`) are not tested here and remain unresolved.  

**Unresolved Alternatives**  
- It is unclear whether `a`, `b`, and `c` are the only facts in the first condition or if other combinations (e.g., `a AND e`) could also trigger "Double points".  
- The role of `e` (store-brand item) and `f` (weekend) in other conditions is not determined by this observation.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02**  
If the customer is a **Member** (b) **and** the order was placed on **Saturday/Sunday** (f), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H02 confirms that **b (Member)** and **f (Saturday)** being true triggers **"Free shipping"**.  
- Other facts (a, c, d, e) are false here, so they do not override this condition.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm if **"Free shipping"** is the only promotion for this condition or if other combinations (e.g., **d + e**) might also trigger it.  
- The order channel (**Website**, not app) and low subtotal (**< CNY 200**) are not relevant here but could matter in other cases.  

**Instance-Specific Guidance:**  
Prioritize **b AND f** as the first condition to check for **"Free shipping"**. If false, evaluate subsequent conditions using the remaining facts.
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill for Instance H03:**

If the customer is a **Member** (b), has a **first order** (a), includes a **store-brand item** (e), and has a **subtotal ≥ CNY 200** (d), but the order was placed via **Website** (not app, ¬c) on a **weekday** (¬f), then **no promotion** applies.  

**Observations:**  
- The example confirms that **a, b, d, e** being true (with **c, f** false) results in the default "No promotion" (feedback: correct).  
- This rules out conditions requiring **c** (app) or **f** (weekend) being true.  
- Alternative explanations (e.g., conditions involving **b AND d** or **e AND f**) are invalidated by the feedback.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions remains unclear, but the example establishes that **a, b, d, e** alone do not trigger any promotion.  
- Future cases should test whether **c** or **f** being true overrides this outcome.  

**Instance-Specific Guidance:**  
- Prioritize checking if **c** (app) or **f** (weekend) are true, as their absence here led to "No promotion."  
- Avoid assuming promotions apply when **a, b, d, e** are true without verifying **c** or **f**.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
If the order was placed through the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**. This overrides other conditions, as seen in this case where the submitted "Double points" was incorrect.  

**Evidence**:  
- The order was placed via the app (`c = true`).  
- Subtotal is CNY 218 (`d = true`).  
- These facts likely trigger the first condition, assigning **"Free shipping"** instead of "Double points".  

**Unresolved Alternatives**:  
- The exact structure of the three ordered conditions remains unknown. Other combinations (e.g., `a AND e` for "Double points") could also apply but were ruled out by the feedback.  
- The role of `f` (Saturday order) and `e` (store-brand item) in other conditions is untested here.  

**Guidance for Future Cases**:  
Prioritize checking if `c AND d` (app + subtotal ≥ CNY 200) applies first, as this likely maps to "Free shipping". If not, evaluate other conditions involving `a`, `e`, or `f`.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
When the customer's first order (a) includes a store-brand item (e), the promotion is **"Double points"**. This overrides other potential conditions, even if the order was placed on a weekend (f). The submitted "CNY 20 off" is incorrect because the applicable condition (a AND e) maps to "Double points" instead.  

**Unresolved Alternatives**:  
- No evidence rules out that a different condition (e.g., f AND d) might apply if the subtotal were ≥200 CNY.  
- The exact mapping of conditions to labels remains partially ambiguous without explicit condition definitions.  

**Instance-Specific Guidance**:  
Prioritize checking if a (first order) and e (store-brand item) are both true. If so, "Double points" is the correct promotion. Avoid assuming "CNY 20 off" applies unless b (membership) or c (app) are true.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the order was placed on a weekend (Saturday or Sunday), apply **Free shipping**. This is supported by trajectory **H06**, where the order day was **Saturday** (fact *f* = true), and the correct promotion was **Free shipping**.  

**Unresolved Alternatives:**  
- It is unclear if other conditions (e.g., *e* = store-brand item) might also trigger **Free shipping** in different cases.  
- The order of condition evaluation (e.g., whether *e OR f* is prioritized over other rules) remains untested in this instance.  

**Instance-Specific Guidance:**  
- For weekend orders (*f* = true), **Free shipping** is likely applicable unless overridden by earlier conditions (e.g., *a AND b* for **Double points**).  
- Verify if *e* (store-brand item) or other facts could conflict with this rule in future cases.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the order is the customer's first (a = true) but the membership is not "Member" (b = false), and the order was placed via app (c = true) but the subtotal is below CNY 200 (d = false), with no store-brand items (e = false) and not on a weekend (f = false), then **none of the three conditions apply**, and the default "No promotion" is used.  

**Observations:**  
- Trajectory H07 confirms that **a** and **c** are true, but **b, d, e, f** are false.  
- The submission of "Double points" was incorrect because the conditions likely required **a AND b** (e.g., first order + membership) or **c AND d** (app + subtotal ≥ 200), neither of which are met.  

**Unresolved Alternatives:**  
- It is unclear which specific conditions map to "Double points" or other labels. The feedback only rules out "Double points" for this case, leaving other possibilities (e.g., "CNY 20 off" or "Free shipping") untested.  

**Guidance:**  
Check if **a AND b** (first order + membership), **c AND d** (app + subtotal ≥ 200), or **e OR f** (store-brand item or weekend) apply. If none do, use the default "No promotion".
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the merchandise subtotal is ≥CNY 200 **and** the order includes a store-brand item (i.e., facts **d** and **e** are both true), then "Free shipping" applies. This is supported by trajectory **H08**, where these two facts were true and the correct promotion was "Free shipping".  

**Unresolved Alternatives:**  
- Other combinations of facts (e.g., **d** alone or **e** alone) might also trigger "Free shipping" in different scenarios, but this case does not rule them out.  
- The exact structure of the three conditions is unknown, so this inference is provisional.  

**Instance-Specific Guidance:**  
Prioritize checking for **d** (subtotal ≥200) and **e** (store-brand item) together when evaluating "Free shipping" promotions.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09**  
If the customer’s first order (`a = true`) and placed on a weekend (`f = true`), apply **Double points**.  

**Observations**  
- `a` (first order) and `f` (weekend) are both true.  
- Other facts (`b`, `c`, `d`, `e`) are false, so no other conditions apply.  
- The default "No promotion" is overridden by the first valid condition.  

**Unresolved Alternatives**  
- The exact mapping of conditions to promotions (e.g., whether `a AND f` → "Double points") is inferred from feedback, but alternative mappings (e.g., `a` alone → "Double points") remain plausible without explicit rules.  

**Cite:** Feedback for H09 confirms "No promotion" is incorrect, implying a promotion applies when `a` and `f` are true.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10:**  
When an order includes a store-brand item **and/or** is placed on a weekend (facts **e** and **f**), the promotion "CNY 20 off" applies. This overrides the default "No promotion" because the combination of **e** (store-brand item) and **f** (weekend) satisfies a condition that triggers a discount.  

**Unresolved Alternative:**  
The exact structure of the three conditions is unclear, but the evidence rules out "No promotion" here. The promotion "CNY 20 off" is likely tied to **e OR f**, while other promotions (e.g., "Free shipping" or "Double points") depend on untested combinations of facts.  

**Supporting Trajectory:**  
- H10: Confirmed that **e** and **f** are true, and "No promotion" is incorrect.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill for Instance H11**  
- **Observation**: The order was placed on **Saturday** (f = true), and the correct promotion was **Free shipping**.  
- **Inferred Rule**: If the order day is **Saturday or Sunday** (f), the promotion is **Free shipping**, regardless of other factors (e.g., subtotal, brand, or membership).  
- **Untested Possibilities**: The promotion might also apply if the order includes a store-brand item (e), but this case confirms that **f alone** is sufficient.  
- **Evidence Rules Out**: The promotion does **not** depend on a prior order count (a), membership status (b), or subtotal (d) in this instance.  
- **Supporting Trajectory**: H11 (order_day = Saturday, submitted "Free shipping" correctly).  

**Guidance for Future Cases**:  
- **Apply "Free shipping"** if the order day is Saturday or Sunday (f = true).  
- **Alternative**: If e (store-brand item) is true, "Free shipping" may also apply, but this case confirms f is sufficient.  
- **Unresolved**: Whether e or f is prioritized in overlapping scenarios (e.g., both e and f true).
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill (Instance-Specific Guidance):**  
If the customer is a **Member** and placed the order through the **App** (facts `b` and `c`), the promotion **"CNY 20 off"** applies. This is supported by trajectory **H12**, where these two facts were true, and the correct label was submitted.  

**Unresolved Alternatives:**  
- The order of conditions could vary (e.g., `a` might trigger a different promotion if prioritized).  
- Other conditions (e.g., `a` or `d`) may apply in different cases but were not triggered here.  

**Caveat:**  
This skill is inferred from a single observation. Further data is needed to confirm that `b` and `c` **always** map to "CNY 20 off" and that no other condition overrides this combination.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When an order is placed via the app (c), includes a store-brand item (e), and has a merchandise subtotal ≥ CNY 200 (d), **"No promotion" is incorrect**. At least one of the three conditions must apply, ruling out the default. The presence of facts **c, d, and e** confirms that the promotion is either **Double points**, **CNY 20 off**, or **Free shipping**. However, without explicit condition mappings, the exact promotion cannot be determined.  

**Unresolved Alternatives:**  
- Cannot distinguish between the three promotions (Double points, CNY 20 off, Free shipping) based on the given facts.  
- No evidence to rule out any of the three promotions.  

**Cited Trajectory ID:** H13 (incorrect submission of "No promotion" confirms it is not the correct label here).
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14**  
If the customer has zero prior orders (`a = true`) **AND** the order includes a store-brand item (`e = true`), apply **"Double points"**.  

**Observations**:  
- `a` (prior orders = 0) and `e` (store-brand item) are both **true** in this case.  
- The submitted label **"No promotion"** was incorrect, confirming that the first condition (involving `a` and `e`) applies.  
- Other facts (`b`, `c`, `d`, `f`) are **false**, so they do not override this condition.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is unknown, but this instance confirms that `a` and `e` together trigger a promotion.  
- Other conditions (e.g., involving `d` or `f`) remain untested here.  

**Future Guidance**:  
Prioritize checking for combinations of `a` and `e` in future cases. If both are true, apply **"Double points"** unless a higher-priority condition explicitly overrides it.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
If the customer is a **Member** (b) **AND** the merchandise subtotal is ≥ CNY 200 (d), apply **Free shipping**.  

**Observations from H15**:  
- **b (Member)** and **d (subtotal ≥ 200)** are true → triggers "Free shipping" (confirmed correct).  
- Other facts (e.g., **e** [store-brand item] or **a** [first order]) are irrelevant here, as they belong to other conditions.  

**Unresolved Alternatives**:  
- Could **e** (store-brand item) or **f** (weekend) be part of another condition? Not tested here, but **e** is true in H15 but not used for the correct label.  
- **Default** remains untested unless all conditions fail.  

**Future Guidance**:  
Prioritize checking **b AND d** first for "Free shipping." If false, evaluate other combinations (e.g., **d AND e** for "CNY 20 off" or **c AND f** for "Double points"). Use default only if all conditions fail.  

**Cited Trajectory**: H15 (correctly applied "Free shipping" via b AND d).
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16:**

- **Observations:**  
  - The customer's first order (a = true), placed via app (c = true), includes a store-brand item (e = true), and was placed on Saturday (f = true).  
  - Membership status is "Regular customer" (b = false), and subtotal is < CNY 200 (d = false).  

- **Inference:**  
  The correct promotion is not "No promotion" (as feedback confirms). Since a, c, e, and f are true, **at least one of the three conditions must apply**. The conditions likely involve combinations of these facts (e.g., a + c, e + f, or others). The evidence **rules out** the default "No promotion" here.  

- **Unresolved Alternatives:**  
  - The exact promotion depends on the order of the three conditions (e.g., whether a + c triggers "Double points," e + f triggers "Free shipping," or another combination).  
  - The false facts (b and d) are irrelevant to this case.  

- **Guidance for Future Cases:**  
  If a = true, c = true, e = true, and f = true, **always prioritize checking promotions tied to these facts** (e.g., first-order + app, weekend + store-brand item). Do not default to "No promotion" without evaluating all conditions.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17:**

- **Observations:**  
  - `a` (first order) is **true**.  
  - `d` (subtotal ≥ CNY 200) is **true**.  
  - `f` (weekend order) is **true**.  
  - `b` (Member), `c` (app), and `e` (store-brand item) are **false**.  

- **Untested Possibility:**  
  The promotion "Free shipping" might require a combination of facts not met here (e.g., `e` or `c`).  

- **Evidence Rules Out:**  
  The submission "Free shipping" is incorrect because the conditions for that promotion likely involve unmet facts (e.g., store-brand items or app usage).  

- **Provisional Skill:**  
  If a customer has their **first order** (`a`), spends **≥ CNY 200** (`d`), and orders on a **weekend** (`f`), the promotion is **not "Free shipping"**. Prioritize conditions involving `a`, `d`, and `f` for alternatives like **"CNY 20 off"** or **"Double points"**.  

- **Unresolved Alternatives:**  
  The exact mapping of conditions to promotions for `a`, `d`, and `f` remains ambiguous. Test if these facts align with "CNY 20 off" or "Double points" in future cases.  

**Trajectory IDs:** H17.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction**  
From this instance, we observe that the customer had **a = true** (first order), **c = true** (app), **d = true** (subtotal ≥200), **e = true** (store-brand item), **b = false** (non-member), and **f = false** (not weekend). The correct label was **"No promotion"**, indicating all three conditions were false.  

This implies the conditions likely required combinations of **b** (membership) or **f** (weekend) to trigger promotions. Since **b** and **f** were false, and the other facts (**a, c, d, e**) were true but not sufficient to satisfy any condition, the default applied.  

**Unresolved Alternatives**:  
- The conditions could involve **b** or **f** in conjunction with other facts (e.g., "b AND d" or "f OR e").  
- The order of conditions matters; if a condition like **"c AND d"** (true here) were first, it would override the default. However, the feedback confirms the default was used, ruling out such a condition.  

**Guidance for Future Cases**:  
- If **b** (membership) or **f** (weekend) is true, prioritize checking conditions involving them.  
- If **a, c, d, e** are true but **b/f** are false, the default **"No promotion"** is likely unless conditions explicitly exclude **b/f**.  

**Example Skill**:  
> **If the order includes a store-brand item (e) and uses the app (c) with subtotal ≥200 (d), but the customer is not a member (b = false) and placed the order on a weekday (f = false), apply the default "No promotion".**
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
# Skill for Instance H19

**Observations:**
- Order placed via app (c = true) and includes a store-brand item (e = true) triggers "Free shipping".
- Other conditions (e.g., a = true, d = false, f = false) do not override this.

**Provisional Rule:**
If the order is placed via the app **AND** includes a store-brand item, apply **"Free shipping"**.

**Unresolved Alternatives:**
- Could other combinations (e.g., a + e, c + d) also trigger "Free shipping"? Not ruled out by this example.
- The exact ordering of conditions remains unspecified, but this case confirms c ∧ e → "Free shipping".

**Instance-Specific Guidance:**
Prioritize checking for (c ∧ e) first when evaluating promotions for app orders with store-brand items.
```
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
**Skill:**  
If the order includes a store-brand item (`e`) **AND** was placed on a weekend (`f`), the promotion is **"No promotion"**, overriding the default. This is supported by trajectory H20, where `e` and `f` were true, but the submitted "Free shipping" was incorrect. Other combinations (e.g., `d` and `e`) may not trigger promotions if `e` and `f` are true. Unresolved: Whether `e` and `f` always override other conditions or if exceptions exist.
```
</trajectory_skill>