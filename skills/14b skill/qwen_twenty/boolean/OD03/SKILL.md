<trajectory_skill id="H01">


**Skill:**  
If the customer's first order (a), is a Member (b), and placed via the app (c), then "Double points" applies.  

**Observations:**  
- Trajectory H01 confirms that conditions a, b, and c together trigger "Double points" (correct submission).  
- Other conditions (e.g., e + f for "CNY 20 off" or d for "Free shipping") are not evaluated here because the first condition is true.  

**Unresolved Alternatives:**  
- It is unclear if other combinations (e.g., e + f without a/b/c) might also trigger "CNY 20 off" in different cases.  
- The rule for "Double points" is confirmed here but may not be universally exclusive to a/b/c in all scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking a + b + c first for "Double points." If false, evaluate e + f for "CNY 20 off," then d for "Free shipping." Default to "No promotion" otherwise.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02**  
If the customer is a **Member** (`b`) **and** the order was placed on **Saturday/Sunday** (`f`), apply **Free shipping**.  

**Observations from H02**:  
- `b` (Member) and `f` (Saturday) are **true**.  
- Other facts (`a`, `c`, `d`, `e`) are **false**.  
- The correct promotion was **Free shipping**, confirming the condition `b AND f` maps to this label.  

**Unresolved Alternatives**:  
- No other conditions are tested here. For example, a condition combining `d` (subtotal ≥ 200) with `c` (app) might exist but is not confirmed.  
- The default "No promotion" remains untested in this case.  

**Future Guidance**:  
Prioritize checking `b AND f` for **Free shipping**. If false, evaluate other conditions (e.g., `d AND c` for "CNY 20 off" or `e AND a` for "Double points"). Use the default only if all conditions fail.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Future Cases

**Observation:**  
In this instance, the customer placed an order via the *Website* (not the app), on a *Wednesday* (not a weekend), with a *first order*, *member* status, a *merchandise subtotal ≥ CNY 200*, and included a *store-brand item*. The correct label was **"No promotion"**, indicating that **none of the three conditions** were satisfied.

**Provisional Skill:**  
If the order is placed via **Website**, **not on a weekend**, and the customer has **not placed prior orders**, **is a member**, **has a subtotal ≥ CNY 200**, and **includes a store-brand item**, then **no promotion** applies. This implies that the conditions for promotions likely involve **order channel (app)**, **weekend placement**, or **non-member status**, which were not met here.

**Unresolved Alternatives:**  
- The three conditions may involve combinations of **order channel**, **weekend**, and **membership status**, but their exact structure is not confirmed.  
- The presence of a **store-brand item** and **high subtotal** might trigger promotions in other scenarios, but not in this case.  

**Supporting Trajectory ID:** H03
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04:**

- **Observations:**  
  The order meets:  
  - `a` (first order), `c` (app), `d` (subtotal ≥200), `e` (store-brand item), `f` (weekend).  
  - `b` (membership) is **false** (due to "Regular customer").  

- **Inferred Condition Logic:**  
  The submission of **"Double points"** was incorrect, ruling out a condition that would trigger it (likely requiring `a`, `b`, and `c` together). The presence of `e`, `f`, and `d` (store-brand, weekend, subtotal ≥200) suggests the **"CNY 20 off"** promotion applies.  

- **Unresolved Alternatives:**  
  - If `c` (app) and `d` (subtotal ≥200) are part of a **"Free shipping"** condition, it might also apply.  
  - The **default** ("No promotion") is only used if all conditions fail, which is not the case here.  

- **Guidance for Future Cases:**  
  Prioritize conditions involving `e` (store-brand), `f` (weekend), and `d` (subtotal ≥200) for **"CNY 20 off"**. Avoid assuming `b` (membership) is true unless explicitly stated.  

**Cited Trajectory ID:** H04.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If an order includes a store-brand item (e) and was placed on a weekend (f), the promotion is **Free shipping**. This combination (e AND f) triggers the third condition, which maps to "Free shipping." The user's submission of "CNY 20 off" is incorrect because it does not match this condition.  

**Unresolved Alternatives:**  
The exact mapping of conditions to labels (e.g., which condition corresponds to "Free shipping") is not fully confirmed, but the trajectory supports that e AND f activates a promotion other than "CNY 20 off."  

**Instance-Specific Guidance:**  
For future cases where e and f are true, prioritize "Free shipping" over other labels. Rule out "CNY 20 off" when d (subtotal ≥ CNY 200) is false.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
- **Observation**: When `a` (first order) and `f` (weekend order) are both true, "Free shipping" is applied.  
- **Supporting Trajectory**: H06 (correct submission).  
- **Untested Possibilities**: Other combinations of facts (e.g., `b` + `d` for "CNY 20 off") may apply in different cases.  
- **Unresolved Alternatives**: Cannot confirm if `a` alone or `f` alone would trigger "Free shipping" without additional data.  

**Guidance**: Prioritize conditions involving `a` and `f` for "Free shipping" when both are true. Validate other conditions (e.g., `b` + `d`) in separate cases.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
- **Observations**:  
  - `a` (first order) is **true**.  
  - `b` (membership is "Member") is **false** (customer is "Regular customer").  
  - `c` (ordered via app) is **true**.  
  - `d` (subtotal ≥ CNY 200) is **false** (CNY 86).  
  - `e` (store-brand item) is **false** (third-party brands).  
  - `f` (weekend order) is **false** (Wednesday).  

- **Condition Analysis**:  
  - **Condition 1**: Likely requires `a AND c` (first order + app). This would be **true**, but the submitted label "Double points" was **incorrect**.  
  - **Condition 2**: Likely requires `d OR f` (subtotal ≥ 200 or weekend). Both are **false**.  
  - **Condition 3**: Likely requires `b` (membership). This is **false**.  

- **Conclusion**:  
  The correct label is **"No promotion"** (default). The user incorrectly assumed "Double points" applied due to `a` and `c`, but the actual condition for "Double points" likely requires **`e`** (store-brand item), which is **false** here.  

- **Unresolved Alternative**:  
  The exact mapping of conditions to labels remains ambiguous without explicit rules. However, the evidence rules out any promotion tied to `a` and `c` alone.  

**Future Guidance**:  
If a promotion requires `a` and `c`, ensure `e` is also true. Otherwise, default to **"No promotion"**.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"**. This is supported by trajectory H08, where both conditions were met, and the correct label was "Free shipping."  

**Unresolved Alternatives:**  
- It is unclear whether the condition requires **both** `d` and `e` (as in this case) or if either alone suffices.  
- No evidence yet confirms if other promotions (e.g., "CNY 20 off") depend on different combinations of facts.  

**Instance-Specific Guidance:**  
Prioritize checking for `d` (subtotal ≥ CNY 200) and `e` (store-brand item) first, as their conjunction triggered the correct promotion here. Avoid assuming other conditions (e.g., `a`, `b`, `c`, `f`) are relevant unless explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
For orders with `prior_completed_orders = 0` **and** placed on **Saturday/Sunday** (`order_day = "Saturday"` or `"Sunday"`), apply **"Double points"**. This overrides the default "No promotion" when both conditions are met.  

**Observations from H09:**  
- `a` (first order) = **true**  
- `f` (weekend order) = **true**  
- Other conditions (`b`, `c`, `d`, `e`) = **false**  

**Untested Possibilities:**  
- Whether other combinations (e.g., `a` alone or `f` alone) could trigger promotions.  
- Whether promotions like "CNY 20 off" or "Free shipping" apply to other fact combinations not observed here.  

**Evidence Rules Out:**  
- "No promotion" is incorrect when `a` and `f` are both true.  
- Promotions tied to `b`, `c`, `d`, or `e` do not apply here.  

**Future Guidance:**  
If an order is the customer’s first (`a = true`) and placed on a weekend (`f = true`), select **"Double points"**. Otherwise, evaluate other conditions or default to "No promotion".  

**Cited Trajectory:** H09 (incorrect submission of "No promotion" confirmed).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If an order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), the promotion is **"Free shipping"**.  

**Observations:**  
- Trajectory H10 confirms that `e` (store-brand item) and `f` (Saturday) are both true.  
- The submitted label "No promotion" was incorrect, ruling out the default.  
- Since `a`, `b`, `c`, and `d` are false, the only active facts are `e` and `f`, which must trigger one of the three conditions.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether `e AND f` → "Free shipping" or another label) is inferred from feedback.  
- Other combinations (e.g., `e OR f`, `e AND d`) are not confirmed but ruled out by the input data.  

**Instance-Specific Guidance:**  
For future cases with `e` and `f` true, apply **"Free shipping"** unless contradicted by other facts.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill for Instance H11**  
If the order was placed on a Saturday or Sunday (f is true), apply **"Free shipping"**.  

**Observations:**  
- In this case, `f` (Saturday) is true, and the correct promotion was **"Free shipping"** (confirmed by feedback).  
- Other facts (a, b, c, d, e) are false, so no other conditions apply.  

**Unresolved Alternatives:**  
- The conditions for other promotions (e.g., "CNY 20 off" or "Double points") are not tested here, as their required facts are false.  
- The exact combination of facts used in the three conditions is not fully determined, but this instance confirms that `f` maps to **"Free shipping"**.  

**Future Guidance:**  
- Prioritize checking `f` (weekend order) for **"Free shipping"**.  
- If `f` is true, apply **"Free shipping"** unless another condition explicitly overrides it.  

**Supporting Trajectory ID:** H11
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12**  
When a customer is a **Member** (b) and places an order via the **App** (c), the promotion is **"CNY 20 off"**.  

**Observations**:  
- The input confirms **b (Member)** and **c (App)** are true.  
- Other conditions (e.g., **d = subtotal < 200**, **e = no store-brand items**, **f = weekday**) are false, so they do not override this rule.  
- The correct label **"CNY 20 off"** aligns with the combination of **b AND c**.  

**Unresolved Alternatives**:  
- The exact mapping of conditions to labels is not fully specified, but **b AND c** is the only tested and confirmed trigger for "CNY 20 off" in this case.  
- Other conditions (e.g., **a = first order**) may be part of different rules but are not relevant here.  

**Future Guidance**:  
Prioritize **b AND c** as the trigger for **"CNY 20 off"**. If conflicting conditions arise, evaluate them in order of precedence.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13:**

- **Observations:**  
  - The order was placed via the app (`c = true`).  
  - Merchandise subtotal ≥ CNY 200 (`d = true`).  
  - The order includes a store-brand item (`e = true`).  
  - Prior orders exist (`a = false`), membership is "Regular customer" (`b = false`), and order day is Wednesday (`f = false`).  

- **Condition Evaluation:**  
  The first applicable condition is likely **`c AND d`** (app + subtotal ≥ 200), which maps to **"Free shipping"**. This overrides the default "No promotion" because the conditions are met.  

- **Unresolved Alternatives:**  
  - The combination `d AND e` (subtotal ≥ 200 + store-brand item) could also trigger a promotion (e.g., "Double points"), but this is untested here.  
  - The feedback rules out "No promotion" but does not confirm which of the other three labels is correct.  

- **Guidance:**  
  Prioritize checking **`c AND d`** first. If true, apply **"Free shipping"**. If false, evaluate other conditions.  

**Supporting Trajectory ID:** H13.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance H14

**Observations:**
- **a** (first order) is **true**.
- **e** (includes store-brand item) is **true**.
- All other facts (b, c, d, f) are **false**.

**Condition Analysis:**
- The only true facts are **a** and **e**. A valid condition could be **a AND e** (e.g., "First order and includes store-brand item"), which would trigger a promotion (e.g., "Double points").
- The submitted label "No promotion" assumes the **default** applies, but this is invalid because **a AND e** is true, overriding the default.

**Unresolved Alternatives:**
- The exact mapping of conditions to labels is unknown. For example, "a AND e" might map to "Double points," "CNY 20 off," or another promotion. However, **"No promotion" is ruled out** due to the true condition.

**Guidance for Future Cases:**
- If **a AND e** is true, apply the corresponding promotion (not "No promotion").
- Verify whether the combination of **a** and **e** (or other true facts) matches any of the three conditions, even if other facts (e.g., d) are false.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
- **Observations**: When a customer is a **Member** (b), has a merchandise subtotal ≥ CNY 200 (d), and includes a store-brand item (e), **Free shipping** is applied.  
- **Untested Possibilities**: Other combinations (e.g., using fact f or c) may trigger different promotions, but this case confirms the rule for **(b AND d)**.  
- **Evidence Rules Out**: Conditions relying on **a** (first order), **c** (app channel), or **f** (weekend) are not triggered here.  
- **Supporting Trajectory**: H15 (correct submission: Free shipping).  

**Guidance**: For future cases, prioritize **(b AND d)** as a trigger for **Free shipping**. If **(b AND d)** is false, check other conditions involving **e** or **f**. Unresolved alternatives: Whether **e** alone or **e AND f** could also trigger promotions.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When a customer places their first order (a) via the app (c) and includes a store-brand item (e), the promotion "Double points" applies. This combination of facts (a, c, e) triggers the promotion, overriding the default "No promotion." The order's subtotal (CNY 86) and weekend placement (f) do not affect this condition.  

**Unresolved Alternatives:**  
Other conditions (e.g., involving weekend + store-brand or app + store-brand) might also apply, but the evidence here confirms the first condition is met.  

**Supporting Trajectory ID:** H16.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill Induction for Instance H17

**Observations:**
- The order qualifies for **a** (first order) and **d** (subtotal ≥ CNY 200), but **not** for **b** (non-member), **c** (website, not app), or **e** (third-party brands).
- The order was placed on **Saturday** (**f** is true).

**Condition Evaluation:**
1. **Condition 1 (d):** Merchandise subtotal ≥ CNY 200 → **True** (applies "CNY 20 off").
2. **Condition 2 (f):** Weekend order → **True** (would apply "Free shipping" if Condition 1 were false).
3. **Condition 3 (a):** First order → **True** (would apply "Double points" if Conditions 1 and 2 were false).

**Conclusion:**
- **"CNY 20 off"** is the first true condition (d), overriding weekend-based promotions. The submitted "Free shipping" was incorrect because **d** takes precedence.

**Unresolved Alternatives:**
- The exact ordering of conditions (e.g., whether "CNY 20 off" is prioritized over weekend promotions) is critical but not explicitly defined in the task. This instance confirms that **d** (subtotal) triggers "CNY 20 off" before **f** (weekend) triggers "Free shipping".

**Instance-Specific Guidance:**
- Always evaluate **d** (subtotal ≥ CNY 200) first, as it directly maps to "CNY 20 off" in this context. Weekend orders (**f**) are secondary unless no other condition applies.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill Induction:**

- **Observations:** The customer is a "Regular customer" (not a "Member"), placed the order via the app, and met the subtotal and store-brand item criteria, but the promotion was "No promotion".
- **Key Insight:** Despite meeting conditions like app usage (c), subtotal ≥ CNY 200 (d), and including a store-brand item (e), the **membership status being "Regular customer"** (not "Member") likely **prevents promotion eligibility**.
- **Unconfirmed Possibility:** Other conditions (e.g., order day, prior orders) might not override membership status.
- **Evidence Rules Out:** A promotion based solely on app usage (c) and subtotal (d) is invalid here, as the default was applied.

**Provisional Skill:**  
If the customer is a "Regular customer" (not "Member"), even with app usage, a high subtotal, and store-brand items, the promotion defaults to **"No promotion"**. This suggests **membership status overrides other conditions** in this instance. Unresolved: Whether other factors (e.g., order day) could override membership status.  

**Instance-Specific Guidance:**  
Check if membership status ("Regular customer") explicitly blocks promotions, regardless of other criteria. Alternative explanations (e.g., order day or prior orders) remain untested.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the order is placed via the app **AND** includes a store-brand item, apply **Free shipping**.  

**Observations from H19:**  
- Confirmed: `c` (App) and `e` (store-brand item) are true → triggers "Free shipping".  
- Ruled out: `d` (subtotal < 200) and `f` (weekday) prevent other promotions.  
- Unrelated: `a` (first order) and `b` (non-Member) do not conflict with this rule.  

**Unresolved Alternatives:**  
- No evidence yet for other combinations (e.g., `a` + `d` for "CNY 20 off").  
- Default "No promotion" remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `c` and `e` first. If both are true, select "Free shipping" immediately.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
When an order has a merchandise subtotal of at least CNY 200 **and** includes a store-brand item, the promotion applied is **"CNY 20 off"**, not "Free shipping". This overrides weekend-based promotions (e.g., Saturday order) because the condition combining **d (subtotal ≥ 200)** and **e (store-brand item)** is evaluated first.  

**Supporting Trajectory ID:** H20 (submission of "Free shipping" was incorrect).  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether "weekend" or "subtotal + store-brand" takes precedence) is not fully confirmed, but this trajectory rules out "Free shipping" as the correct label here.  
- Other combinations (e.g., "CNY 20 off" based on membership or app usage) remain untested.  

**Future Guidance:**  
If an order meets **d (subtotal ≥ 200)** and **e (store-brand item)**, apply **"CNY 20 off"** before considering other conditions.
</trajectory_skill>