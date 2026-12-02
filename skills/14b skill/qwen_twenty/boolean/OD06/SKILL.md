<trajectory_skill id="H01">


**Skill:**  
If the order is placed via the app (c) **AND** includes a store-brand item (e), apply **"Free shipping"**.  

**Observations from H01:**  
- The order was placed via the app (c = true) and included a store-brand item (e = true), satisfying the condition for "Free shipping".  
- Other conditions (e.g., subtotal ≥ CNY 200, weekend order, membership status) were false, so they did not override this rule.  

**Unresolved Alternatives:**  
- The exact structure of the three ordered conditions is not fully confirmed, but the combination of **c AND e** is strongly supported by H01.  
- Other conditions (e.g., involving membership or subtotal) remain untested in this case.  

**Future Guidance:**  
Prioritize checking for **app placement (c)** and **store-brand inclusion (e)** first, as their conjunction triggers "Free shipping". If neither applies, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
For orders with a **Member** status (b), **merchandise subtotal ≥ CNY 200** (d), and **store-brand item** (e), the first applicable promotion is **"Double points"** (Condition 1: b). This overrides the default "No promotion" because the customer meets the criteria for Condition 1.  

**Observations:**  
- **b** (Member) is true.  
- **d** (subtotal ≥ 200) is true.  
- **e** (store-brand item) is true.  
- **a**, **c**, **f** are false.  

**Unresolved Alternative:**  
If Condition 1 were structured differently (e.g., requiring **d AND e**), the promotion might instead be **"CNY 20 off"**. However, the feedback confirms **"No promotion"** is incorrect, ruling out the default.  

**Instance-Specific Guidance:**  
Prioritize **Condition 1** (b) when **Member** status is true, as it directly triggers **"Double points"**. Do not assume the default applies if any condition is met.  

**Trajectory ID:** H02.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the order is the customer's first (a), the merchandise subtotal is at least CNY 200 (d), and the order includes a store-brand item (e), then "Free shipping" applies.  

**Observations from H03:**  
- **a (true)**: Prior completed orders = 0.  
- **d (true)**: Subtotal = CNY 218 ≥ 200.  
- **e (true)**: Includes a store-brand item.  
- **b (false)**: Membership is "Regular customer", not "Member".  
- **c (false)**: Order placed via Website, not app.  
- **f (false)**: Order day = Wednesday (not weekend).  

**Condition Mapping:**  
The correct promotion ("Free shipping") was triggered by the combination of **a**, **d**, and **e**. Since these facts are all true in this case, they must be part of a condition that maps to "Free shipping". Other facts (b, c, f) are false and thus irrelevant here.  

**Unresolved Alternatives:**  
- It is unclear whether the condition requires **a AND d AND e** or if **a AND d** alone suffices (with **e** being part of a different condition).  
- The exact order of the three conditions is not confirmed, but the first true condition would have been triggered.  

**Instance-Specific Guidance:**  
Prioritize checking for **a AND d** (first order + subtotal ≥ 200) and **e** (store-brand item) as potential triggers for "Free shipping". If **a AND d** is true, it may override the need to evaluate **e** in this context.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04:**

- **Observations:**  
  - `a = true` (first order), `c = true` (placed via app), but `d = false` (subtotal < CNY 200), `e = false` (no store-brand item), `b = false` (not a "Member"), and `f = false` (not weekend).  
  - The submitted label "No promotion" was correct, implying **none of the three ordered conditions were satisfied**.  

- **Provisional Rule:**  
  If the order is the customer’s first (`a = true`) **and** the subtotal is < CNY 200 (`d = false`), **and** the order lacks a store-brand item (`e = false`), then the default "No promotion" applies.  

- **Unresolved Alternatives:**  
  - The three conditions could involve combinations like `(a AND d)`, `(b OR e)`, and `(c AND f)`, but this case rules out any condition relying on `d`, `e`, or `f` being true.  
  - Trajectory H04 confirms that `a` alone is insufficient to trigger a promotion without meeting additional criteria (e.g., `d` or `e`).  

**Future Guidance:**  
Check if `d` or `e` are true when `a` is true; if not, default to "No promotion".
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill:**  
When a customer is a **Member** (b) and places an order on **Saturday/Sunday** (f), the promotion is **"Free shipping"**. This overrides the **"CNY 20 off"** condition that might otherwise apply for **Member + subtotal ≥ CNY 200** (b + d).  

**Observations from H05:**  
- **b (Member)** and **f (Saturday)** are true, satisfying a weekend-member condition.  
- **d (subtotal ≥ 200)** is also true, but the feedback invalidates "CNY 20 off", suggesting the weekend-member rule (b + f) takes precedence.  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., weekend vs. subtotal) is unclear.  
- No evidence yet confirms if **"Double points"** or **"No promotion"** could apply here.  

**Instance-Specific Guidance:**  
Prioritize **b + f** (Member + weekend) for **"Free shipping"** over **b + d** (Member + subtotal ≥ 200) when both are true.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Induction:**  
If the customer's first order (`a`) is true, then **"Double points"** is applied. This is supported by trajectory **H06**, where `a` was true and the promotion matched. Other conditions (e.g., `b` + `e`, `f` + `c`) remain untested in this case but are structurally required to use all six facts exactly once across the three conditions. The evidence rules out the possibility that `a` was false here, as it directly triggered the promotion.  

**Unresolved Alternatives:**  
- Whether `b` + `e` (member + store-brand item) would apply if `a` were false.  
- Whether `f` + `c` (weekend + app) would apply if `a` and `b` were false.  

**Instance-Specific Guidance:**  
Prioritize checking `a` (first order) first. If true, apply **"Double points"**. Otherwise, evaluate subsequent conditions involving `b`, `c`, `d`, `e`, `f`.
</trajectory_skill>

<trajectory_skill id="H07">


**Provisional Skill for Instance H07**  
If the order was placed via the app **and** the merchandise subtotal is ≥ CNY 200, apply **"Free shipping"**.  

**Observations from Trajectory H07**:  
- Confirmed: `c` (App) and `d` (≥ CNY 200) are true.  
- Unconfirmed: No evidence rules out other conditions (e.g., `f` [weekend] or `e` [store-brand item]) being part of alternative rules.  

**Unresolved Alternatives**:  
- Could `f` (weekend) or `e` (store-brand) be part of other conditions (e.g., `CNY 20 off` or `Double points`) in different cases?  
- The default "No promotion" remains untested here.  

**Instance-Specific Guidance**:  
Prioritize checking **`c AND d`** first for "Free shipping". If false, evaluate other conditions (e.g., `f` or `e`) in order.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
When the order is placed via Website (¬c), merchandise subtotal is < CNY 200 (¬d), and no store-brand items (¬e), the default "No promotion" applies. This example confirms that even with membership (b) and non-first-order status (¬a), the absence of app usage (¬c), low subtotal (¬d), and third-party brands (¬e) rules out all three conditions, leaving the default as the only valid option.  

**Unresolved Alternatives:**  
- The three conditions could involve combinations of (a, b, f), (c, d, e), or other groupings not tested here.  
- No evidence confirms whether membership (b) or weekend orders (f) are part of any active promotion conditions.  

**Instance-Specific Guidance:**  
Focus on the interplay between order channel (c), subtotal (d), and product brands (e) as critical factors for promotion eligibility. If these are unmet, default to "No promotion" regardless of membership or order history.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance H09

**Observation:** When all three conditions are unmet (i.e., none of the facts `a`, `b`, `c`, `d`, `e`, or `f` are true), the default label **"No promotion"** applies. This is confirmed by the correct submission for H09, where all six facts were false, leading to the default.

**Key Inference:**  
- **Unmet conditions** (e.g., `a` is false due to prior orders, `b` is false due to "Regular customer", etc.) **directly trigger the default**.  
- The example establishes that **no promotion is applied** when **none of the three conditions** (built from the six facts) are satisfied.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions (e.g., which facts are grouped with AND/OR) is unknown. However, the default is only used when **all conditions are false**, as in H09.  
- Future cases must evaluate the three conditions in order, prioritizing the first true condition, and defaulting only if all are false.  

**Instance-Specific Guidance:**  
If an order has **no true facts among `a`, `b`, `c`, `d`, `e`, or `f`**, apply **"No promotion"**. Otherwise, evaluate the three conditions sequentially.  

**Supporting Trajectory ID:** H09.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
- **Observations**: The order was placed on a weekend (`f = true`), and the customer is a member (`b = true`) and used the app (`c = true`). The subtotal was below CNY 200 (`d = false`), and no store-brand items were included (`e = false`).  
- **Condition Evaluation**:  
  - If the first condition checks for weekend orders (`f`), it would trigger **"Free shipping"**.  
  - The submitted label **"Double points"** likely corresponds to a condition that was not met (e.g., requiring a higher subtotal or store-brand items).  
- **Unresolved Alternative**: The exact order of conditions is unknown, but the weekend order (`f`) appears to be a stronger trigger than the app/member combination (`b` and `c`).  
- **Guidance**: Prioritize weekend (`f`) or subtotal (`d`) conditions first, as they may override app/member-based promotions.  

**Provisional Skill**:  
If the order was placed on a weekend (`f = true`), apply **"Free shipping"** before evaluating other conditions.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill for Instance H11**  
If the customer's first order (`a = true`) **and** they are a member (`b = true`), the promotion is **"Double points"**.  

**Observations:**  
- Trajectory H11 confirms `a` and `b` are true, triggering the first condition.  
- The submitted "Free shipping" is incorrect because the first condition (Double points) takes precedence.  
- The weekend order day (`f = true`) is irrelevant here, as the first condition is already satisfied.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unknown, but this instance confirms that `a ∧ b` maps to "Double points."  
- Other conditions (e.g., involving `c`, `d`, or `e`) remain untested in this case.  

**Future Guidance:**  
Prioritize checking `a ∧ b` first for "Double points" when both are true. Avoid assuming promotions based on later conditions (e.g., `f`) if earlier conditions are met.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12:**

- **Observation:** When the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item, the promotion is **"Free shipping"**.  
- **Supporting Evidence:** Trajectory H12 confirms this: `d` (subtotal ≥ 200) and `e` (store-brand item) are true, and "Free shipping" was correctly applied.  
- **Unresolved Alternatives:** Other conditions (e.g., involving `a`, `b`, or `c`) could also trigger promotions, but they are not tested here.  
- **Instance-Specific Guidance:** Prioritize checking `d` and `e` first for "Free shipping" in future cases.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
When an order is the customer's first (a), the customer is a Member (b), and the order was placed via the app (c), the promotion is **"Double points"**. This combination of facts (a, b, c) takes precedence over other conditions. The presence of a store-brand item (e) and subtotal ≥ CNY 200 (d) does **not** independently trigger "Free shipping" unless the order was placed on a weekend (f), which is false here. The incorrect submission of "Free shipping" was based on untested assumptions about the conditions, as the actual promotion depends on the prioritized condition (a AND b AND c).  

**Unresolved Alternatives**:  
- The exact conditions mapping to "CNY 20 off" or "No promotion" remain unclear.  
- Whether "Free shipping" requires only (e AND d) or (f) alone is not confirmed by this case.  

**Cite**: Trajectory H13 shows that (a, b, c) → "Double points" overrides other facts.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If an order includes a store-brand item (fact e), check if it triggers a promotion in the third condition. In this case, the third condition (likely `e OR f`) was true due to `e`, overriding the default "No promotion" and requiring "Free shipping" instead.  

**Instance-Specific Guidance:**  
- **Fact e** (store-brand item) is true here, which may activate a promotion in the third condition.  
- The default "No promotion" is incorrect when a condition (e.g., `e OR f`) is met.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unknown, but fact e being true in this case rules out "No promotion" as the correct label.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When an order has a merchandise subtotal ≥ CNY 200 (d), includes a store-brand item (e), and was placed on a weekend (f), the promotion is **not** "CNY 20 off". This observation rules out the possibility that the first condition maps to "CNY 20 off" in this scenario. The correct promotion likely depends on a different combination of facts, such as (d AND f) → "Free shipping" or (e AND f) → "Double points", but this remains unresolved without further data.  

**Supporting Trajectory ID:** H15  
**Unresolved Alternatives:** The exact mapping of conditions to promotions is ambiguous, but "CNY 20 off" is invalid here. Future cases should prioritize checking for (d AND f) or (e AND f) over (d AND e) when all three facts (d, e, f) are true.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Future Cases:**
- **Observation:** When an order includes a store-brand item (`e`) and was placed on a weekend (`f`), the promotion is **"Free shipping"**.
- **Untested Possibility:** If the promotion logic for weekends or store-brand items differs (e.g., combined with membership status), this could change.
- **Evidence Rules Out:** The submission "Double points" is incorrect here because the conditions for that promotion (e.g., first order, app usage, or membership alone) are not met. The correct trigger is the combination of `e` and `f`.
- **Cite:** This conclusion is based on the feedback for observation H16, where `e` and `f` were true, but "Double points" was incorrectly applied.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the customer's first order (a) and merchandise subtotal ≥ CNY 200 (d), then **Free shipping** applies.  

**Observations:**  
- In **H17**, `a = true` (prior orders = 0) and `d = true` (subtotal = 218 CNY).  
- Other facts (`b = false`, `c = false`, `e = false`, `f = false`) do not trigger other conditions.  
- The correct promotion was **Free shipping**, confirming this rule.  

**Unresolved Alternatives:**  
- No evidence rules out other combinations (e.g., `d` alone or `d AND e`) as potential triggers for **Free shipping**.  
- Future cases must test if `a` or `d` alone suffice, or if additional facts are required.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `a` and `d` for **Free shipping**. If unresolved, default to evaluating `e` or `f` for other promotions.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
For orders from a **Member** via the **App** (conditions b and c), apply **Double points**. This overrides other promotions like "Free shipping" which may require different criteria (e.g., weekend orders or store-brand items).  

**Observations:**  
- Trajectory H18 confirms that **b (Member)** and **c (App)** are true, triggering the first valid condition.  
- The incorrect submission of "Free shipping" suggests that the promotion logic for free shipping (likely requiring **d** and **f**) was misapplied.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., which combination triggers "CNY 20 off") remains unspecified.  
- No evidence yet rules out other promotions for this case.  

**Instance-Specific Guidance:**  
When **b** and **c** are true, prioritize **Double points**. Avoid assuming "Free shipping" unless **d** and **f** are also met.
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
**Provisional Skill for Instance H19:**

Observations establish:
- `a` (first order) and `b` (Member) are true.
- `c` (app) is false (order via Website).
- `d` (subtotal ≥200) is true.
- `e` (store-brand item) and `f` (weekend) are false.

Untested possibility: The promotion for `a AND d` might be "CNY 20 off," but the feedback rules this out. The correct promotion likely depends on `b` (Member) and `a` (first order) being true, which aligns with "Double points" if `c` (app) is not required. However, unresolved alternatives exist: if `d` (subtotal) triggers "Free shipping" instead, the correct label could be "Free shipping."

**Conclusion:** The correct promotion is not "CNY 20 off." Prioritize checking if `a AND b` (first order + Member) applies to "Double points" or if `d` (subtotal) triggers "Free shipping."  
**Cite:** Trajectory H19 confirms `a`, `b`, and `d` are true, but `c`, `e`, and `f` are false.
```
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the order is placed via the app **AND** includes a store-brand item, apply **Free shipping**.  

**Observations:**  
- Trajectory H20 confirms `c` (App) and `e` (store-brand item) are true, triggering "Free shipping."  
- Other facts (`a`, `b`, `d`, `f`) are false, ruling out other conditions.  

**Unresolved Alternatives:**  
- No evidence confirms whether "Free shipping" requires only `c` or `e` alone, or if other combinations (e.g., `c OR e`) could also apply.  
- Default behavior ("No promotion") remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `c` and `e` for "Free shipping" unless contradicted by other facts.
</trajectory_skill>