<trajectory_skill id="H01">


**Provisional Skill for Instance H01**  
- **Observations**:  
  - The customer is a first-time orderer (`a = true`) and a "Member" (`b = true`).  
  - The order includes a store-brand item (`e = true`) and has a subtotal ≥ CNY 200 (`d = true`).  
  - The promotion applied was **"CNY 20 off"**.  

- **Inferred Condition Logic**:  
  The first true condition likely evaluates **`a AND b`** (first-time member) to trigger **"CNY 20 off"**. This is supported by the feedback confirming "CNY 20 off" as correct.  

- **Unresolved Alternatives**:  
  Other combinations (e.g., `d AND e` or `a AND d`) could also be true here but are untested. The order of condition evaluation remains unspecified.  

- **Guidance for Future Cases**:  
  If `a` (first-time order) and `b` (member) are both true, prioritize **"CNY 20 off"** unless a higher-priority condition (not tested here) overrides it.  

**Cited Trajectory ID**: H01
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the order was placed via the app (c) **and** on a weekend (f), then "Free shipping" applies.  

**Observations:**  
- For H02, `c = true` (App), `f = true` (Saturday), and the correct label was "Free shipping".  
- This suggests a condition combining `c AND f` triggers "Free shipping".  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `b`, `d`, or `e`) remain untested in this case.  
- The exact structure of the three ordered conditions is not fully determined, but `c AND f` is confirmed as a valid trigger for "Free shipping".  

**Instance-Specific Guidance:**  
Prioritize checking if `c AND f` is true first, as it directly maps to "Free shipping" in this case. If false, evaluate other conditions involving remaining facts.
</trajectory_skill>

<trajectory_skill id="H03">


**Provisional Skill for Instance H03**  
Observations:  
- The customer had **a = true** (first order) and **e = true** (store-brand item), yet **"Double points"** was **incorrect**.  
- **b = false** (not a "Member"), **c = false** (not app-based), **d = false** (subtotal < CNY 200), **f = false** (not weekend).  

**Inference**:  
- The presence of **a AND e** does **not** guarantee **"Double points"** (as submitted here).  
- The correct promotion for this case must be **"No promotion"** (default) or another label not triggered by the observed facts.  
- **Untested possibilities**: Conditions involving **a OR e** (e.g., "CNY 20 off" or "Free shipping") might apply, but feedback rules out **"Double points"**.  

**Guidance for Future Cases**:  
- If **a AND e** are true, **do not assume "Double points"** without confirming other conditions.  
- Consider **default ("No promotion")** if no explicit conditions are met.  
- Unresolved alternatives: Conditions involving **d, c, or f** may override **a AND e** in priority order.  

**Cited Trajectory**: H03 (incorrect "Double points" submission).
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04**  
When all three conditions are unmet (e.g., no first order, non-member, non-app channel, <CNY200 subtotal, no store-brand items, weekday), the default "No promotion" applies. The submission "CNY 20 off" was incorrect because the conditions for that promotion (likely requiring membership and app use) were unmet.  

**Unresolved Alternatives**  
- The exact mapping of conditions to labels (e.g., which facts trigger "CNY 20 off") remains ambiguous.  
- The default label ("No promotion") is confirmed here but could vary in other cases.  

**Future Guidance**  
Prioritize checking if any of the three conditions are met. If not, apply "No promotion" as the default. Verify fact combinations (e.g., "Member" + "app" for "CNY 20 off") against the input data.  

**Supporting Trajectory ID**: H04
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05:**

- **Observations:**  
  - Fact `d` (merchandise subtotal ≥ CNY 200) is **true**.  
  - Facts `a`, `b`, `c`, `e`, `f` are **false**.  
  - Only one fact (`d`) is true, so the promotion must be tied to `d`.  

- **Inference:**  
  The correct label is **not** "No promotion" (default), as feedback confirms. Since `d` is the only true fact, the first condition (which must use `d`) applies. Common promotions tied to order amount (e.g., **Free shipping** for subtotal ≥ CNY 200) are more likely than discounts (e.g., **CNY 20 off**) for non-members.  

- **Unresolved Alternatives:**  
  Without explicit conditions, we cannot rule out `d` mapping to **"CNY 20 off"**. However, **"Free shipping"** is the most plausible option given typical retail logic.  

- **Guidance for Future Cases:**  
  If `d` is true and no other facts apply, prioritize **"Free shipping"** unless evidence contradicts it. Verify if `d` maps to a discount or shipping promotion in the task’s condition definitions.  

**Label:** `Free shipping` (based on `d` being true).
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
If the customer is a first-time order (a) **and** a member (b), then "Double points" is applied.  

**Observations from H06**:  
- `a` (first order) and `b` (member) are both true.  
- `c` (app order) is false (website), `d` (subtotal ≥ 200) is false (86 CNY), `e` (store-brand item) is false (third-party only), and `f` (weekend) is true (Saturday).  

**Untested possibilities**:  
- Whether other combinations (e.g., `f` alone or with other facts) could also trigger "Double points" in other cases.  

**Evidence rules out**:  
- Conditions relying on `c`, `d`, or `e` being true, as they are false here.  

**Guidance for future cases**:  
Prioritize checking if `a` and `b` are both true first, as this combination directly maps to "Double points" in this instance. If not, evaluate other conditions involving `f`, `d`, or `c` in order.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
For orders with `prior_completed_orders = 0` (a) and `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (d), the promotion is **"CNY 20 off"**. This overrides other potential conditions (e.g., membership/app usage for "Double points" or store-brand/weekend for "Free shipping").  

**Observations from H07:**  
- a (first order) and d (subtotal ≥ 200) are **true**, triggering "CNY 20 off".  
- e (store-brand item) and f (weekend) are **false**, ruling out "Free shipping".  
- b (member) and c (app) are **true**, but their condition (likely "Double points") is **not evaluated** because earlier conditions took precedence.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether "a AND d" is prioritized over "b AND c") is unclear.  
- No evidence yet confirms if "Double points" applies to members using the app.  

**Instance-Specific Guidance:**  
Always check if `a AND d` applies first (for "CNY 20 off"), as it is explicitly met here. Avoid assuming "Free shipping" unless e or f is true.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill Induction:**

- **Observations:**  
  This order has a subtotal < CNY 200 (d false), was placed via **Website** (c false), includes a store-brand item (e true), and was placed on **Saturday** (f true). The customer is a **Member** (b true) and has **zero prior orders** (a true). The correct label is **"No promotion"**, indicating none of the three conditions were triggered.

- **Unconfirmed Possibilities:**  
  The conditions could involve combinations like **(c AND d)**, **(e AND f)**, or **(a AND b)**, but these are **not sufficient** to trigger a promotion in this case. For example, **(e AND f)** is true (store-brand item + weekend), but it does not override the default. Similarly, **(a AND b)** (first order + member) is true but does not apply here.

- **Confirmed Exclusions:**  
  The conditions **do not** include **(c OR d)** (app or subtotal ≥ 200), **(e OR f)** (store-brand item or weekend), or **(a AND b)** (first order + member) as standalone triggers. If they did, this order would have triggered a promotion, contradicting the feedback.

- **Instance-Specific Guidance:**  
  When **c (Website)** and **d (subtotal < 200)** are false, and **e (store-brand item)** and **f (weekend)** are true, **no promotion** applies unless additional facts (e.g., **c** or **d**) are present. This suggests promotions require **app usage** or **higher subtotal** to activate, even if other conditions are met.

- **Unresolved Alternatives:**  
  Other condition structures (e.g., **(a AND e)** or **(b AND f)**) might explain this outcome, but they are not confirmed due to insufficient data. The feedback only rules out the submitted label, not all possibilities.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When an order is placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion is **"Double points"**.  

**Observations from H09:**  
- **c** (app) and **d** (subtotal ≥ 200) are true → triggers "Double points".  
- **e** (store-brand item) is true but irrelevant here, as the first condition (c + d) is satisfied.  
- **a** (prior orders = 2), **b** (non-member), and **f** (weekday) are false, ruling out other conditions.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., **e + f** or **a + b**) trigger different promotions? Not in this case, as **e + f** is false (f = Wednesday), and **a + b** is false.  
- The default ("No promotion") is only used if all three conditions are false.  

**Instance-Specific Guidance:**  
Prioritize conditions using **c** and **d** first. If met, apply "Double points". Otherwise, evaluate **e + f** or **a + b**.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the customer is a "Member" (b) **AND** the merchandise subtotal is ≥ CNY 200 (d), then apply **"CNY 20 off"**. This is supported by observation **H10**, where both b and d were true, and the correct label was "CNY 20 off".  

**Unresolved Alternatives:**  
Other combinations (e.g., involving a, c, or f) might also trigger "CNY 20 off" or other promotions, but this example confirms the validity of the (b AND d) condition. Further data is needed to rule out alternative mappings.  

**Instance-Specific Guidance:**  
Prioritize checking for (b AND d) first when evaluating promotions. If true, apply "CNY 20 off" immediately. If false, proceed to evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill for Instance H11**  
- **Observations**:  
  - **e** (store-brand item) and **f** (weekend order) are **true**.  
  - **a** (first order), **b** (member), **c** (app), and **d** (subtotal ≥ 200) are **false**.  
  - Submitted label "CNY 20 off" was **incorrect**, ruling out any condition tied to that label.  

- **Inference**:  
  The promotion likely depends on **e AND f** (store-brand item + weekend order). Since this combination is true, the correct label is **not** "No promotion" or "CNY 20 off." The remaining options are "Double points" or "Free shipping."  

- **Unresolved Alternatives**:  
  - Cannot confirm whether **e AND f** maps to "Free shipping" or "Double points" without further data.  
  - The rule for "CNY 20 off" (e.g., subtotal ≥ 200) is explicitly **false** here, so it is ruled out.  

- **Instance-Specific Guidance**:  
  Prioritize conditions involving **e** (store-brand item) and **f** (weekend) for promotions. Avoid assuming "CNY 20 off" applies unless **d** (subtotal ≥ 200) is true.  

**Supporting Trajectory**: H11 (feedback confirms "CNY 20 off" is invalid).
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations from H12:**  
- `e` (store-brand item) and `f` (Saturday) are both **true**, triggering the promotion.  
- Other conditions (e.g., `a` and `c` for first-order/app, or `d` for subtotal ≥ CNY 200) are **false** here.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `e AND f` always maps to "Free shipping" or if other combinations (e.g., `c AND d`) might also trigger it.  
- The default ("No promotion") remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize checking for `e` and `f` first, as their combination directly activates "Free shipping" in this case.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13:**

- **Observations:**  
  - The order was placed via **App** (c) and on a **Saturday** (f).  
  - The merchandise subtotal is **≥ CNY 200** (d), but **no store-brand item** is included (e = false).  
  - The customer is a **Member** (b) with **zero prior orders** (a).  

- **Condition Analysis:**  
  - **Condition 1:** Likely `a AND b` (first order + member) → "Double points" (untested here).  
  - **Condition 2:** Likely `d AND e` (subtotal ≥200 + store-brand) → "CNY 20 off" (e is false, so this condition fails).  
  - **Condition 3:** Likely `c AND f` (App + weekend) → "Free shipping" (both true, so this applies).  

- **Conclusion:**  
  The correct promotion is **"Free shipping"** (Condition 3). The user’s submission of "CNY 20 off" was incorrect because **Condition 2** (d AND e) is invalid (e is false).  

- **Unresolved Alternative:**  
  If the promotion rules prioritize `d` (subtotal ≥200) over `c AND f`, the answer might differ, but this case confirms `c AND f` takes precedence when valid.  

**Guidance for Future Cases:**  
Check for **App + weekend** (c AND f) first, as it applies here. Avoid assuming "CNY 20 off" unless both `d` and `e` are true.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill for Instance H14:**

- **Observations:**  
  - The order includes a store-brand item (**e = true**) and has a merchandise subtotal ≥ CNY 200 (**d = true**).  
  - The order was placed on Saturday (**f = true**), but the order channel was "Website" (**c = false**) and membership status is "Regular customer" (**b = false**).  

- **Condition Mapping:**  
  - The correct label **"Double points"** was applied. This aligns with a condition requiring **d AND e** (subtotal ≥ 200 **and** store-brand item).  
  - Other conditions (e.g., **f AND c** for "CNY 20 off" or **b** for "Free shipping") are **not met** due to **c = false** and **b = false**.  

- **Unresolved Alternatives:**  
  - The exact structure of the three ordered conditions is not fully confirmed, but **d AND e** is strongly supported by this case.  
  - Alternative explanations (e.g., **e OR f** triggering "Double points") are not ruled out but lack evidence here.  

**Guidance for Future Cases:**  
If an order includes a store-brand item (**e**) and has a subtotal ≥ CNY 200 (**d**), apply **"Double points"**. Verify other conditions only if **d AND e** are false.  

**Cited Trajectory:** H14.
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill for Instance H15**  
When `a` (first order), `c` (app), and `f` (weekend) are all true, the promotion is not "No promotion." The correct label depends on which of these facts triggers the first applicable condition. For example:  
- If **Condition 1** is `a AND d` (but `d` is false here), it fails.  
- If **Condition 2** is `c OR e` (but `e` is false), it fails.  
- If **Condition 3** is `f` (true), it applies, mapping to a promotion like "Free shipping" or "Double points."  

**Observations**  
- The submission "No promotion" was incorrect, ruling out the default.  
- Untested: Whether `a`, `c`, or `f` individually or in combination (e.g., `a AND c`, `c AND f`) trigger a promotion.  
- Supported by trajectory H15 (facts: `a`, `c`, `f` true; feedback: "No promotion" is wrong).  

**Future Guidance**  
Check if any of the true facts (`a`, `c`, `f`) are part of the first applicable condition. Avoid defaulting to "No promotion" when at least one fact is true. Alternative explanations include:  
- `a` alone might trigger a promotion (e.g., "Double points").  
- `c` and `f` together might trigger "Free shipping."  
- Further data is needed to confirm the exact condition mappings.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Instance H16**  
- **Observations**:  
  - **a (first order)** and **d (subtotal ≥ CNY 200)** are both true.  
  - **b (membership)** is false (customer is a "Regular customer").  
  - **c (app)** and **f (weekend)** are false.  
  - **e (store-brand item)** is false.  

- **Condition Mapping**:  
  - **Condition 1**: `a AND d` → **Double points** (applies here).  
  - **Condition 2**: `b AND e` → **CNY 20 off** (ruled out by false b and e).  
  - **Condition 3**: `c OR f` → **Free shipping** (ruled out by false c and f).  

- **Conclusion**:  
  The promotion **"Double points"** is triggered when the order is the customer’s first (**a**) **and** the subtotal meets the threshold (**d**). Other conditions (e.g., membership, app usage, weekend) are irrelevant here.  

- **Unresolved Alternatives**:  
  The exact structure of the three conditions (e.g., whether `a AND d` is the first condition) is inferred from this case. Future cases must verify if this logic holds.  

**Instance-Specific Guidance**:  
Check for **a (first order)** and **d (subtotal ≥ CNY 200)** first. If both are true, apply **Double points**. Otherwise, proceed to evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17**  
When the order includes a store-brand item (`e = true`), a promotion is applicable, and the default "No promotion" is incorrect. This observation rules out the possibility that `e` alone or in combination with other facts (e.g., `e AND d`, `e AND f`) might not trigger a promotion. However, unresolved alternatives remain: the specific promotion type (e.g., "Double points" vs. "CNY 20 off") depends on the exact condition structure, which is not fully determined here.  
**Supporting Trajectory ID**: H17.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
When an order includes a store-brand item (e) **and** the merchandise subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"** (Condition 1). This overrides the possibility of "Free shipping" (which may depend on other factors like order channel or day).  

**Observations from H18:**  
- **True facts:** a (first order), d (subtotal ≥ 200), e (store-brand item).  
- **False facts:** b (not "Member"), c (not app), f (not weekend).  
- The submitted label **"Free shipping"** was incorrect because **Condition 1** (e AND d) applies, triggering **"CNY 20 off"** instead.  

**Unresolved Alternatives:**  
- The exact conditions for "Free shipping" are unclear (not tested here).  
- Other combinations of facts (e.g., a AND d) might have been assumed but are ruled out by this instance.  

**Instance-Specific Guidance:**  
Prioritize **Condition 1** (e AND d → "CNY 20 off") when both are true. Avoid assuming "Free shipping" based solely on subtotal (d) or order channel (c).
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
When a customer is a first-time order (a), a member (b), and placed the order via the app (c), the promotion is **"Double points"**. This combination (a AND b AND c) triggers the first condition, overriding other possibilities.  

**Observations from H19:**  
- **True:** a (prior orders = 0), b (Member), c (App).  
- **False:** d (subtotal < 200), e (no store-brand items), f (not weekend).  

**Unresolved Alternatives:**  
- The exact conditions for "CNY 20 off" or "Free shipping" are not confirmed here.  
- No evidence rules out that other conditions (e.g., d AND e) might apply in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize the **a AND b AND c** condition for "Double points" when all three facts are true. Avoid assuming "CNY 20 off" unless d (subtotal ≥ 200) is explicitly met.  

**Cited Trajectory:** H19 (incorrect submission of "CNY 20 off" despite a, b, c being true).
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the customer is a **Member** and placed the order via the **App**, apply **"Double points"**. This is supported by observation H20, where `b = true` (Member) and `c = true` (App) triggered "Double points" correctly.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `d`, `e`, or `a/f`) remain untested in this case.  
- The exact mapping of conditions to labels (e.g., whether "Double points" is the first condition) is inferred from the example but not explicitly confirmed.  

**Instance-Specific Guidance:**  
Prioritize checking `b` and `c` first for "Double points." If false, evaluate combinations of `d` and `e` for "CNY 20 off," then `a` or `f` for "Free shipping." Default to "No promotion" if none apply.
</trajectory_skill>