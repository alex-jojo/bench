<trajectory_skill id="H01">


**Skill Induction**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact **d**), the promotion applied is **"CNY 20 off"**. This is supported by trajectory **H01**, where the subtotal was CNY 218 (≥200), and the correct submission was **"CNY 20 off"**.  

**Unresolved Alternatives**  
Other conditions (e.g., combinations of facts **a**, **b**, or **e**) might also trigger "CNY 20 off" in different cases, but this single example confirms **d** as a sufficient condition. Further data is needed to rule out or confirm overlapping conditions.  

**Instance-Specific Guidance**  
Prioritize checking **d** (subtotal ≥200) first. If true, apply **"CNY 20 off"**. If false, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill:**  
If the customer is a **Member** and placed the order via the **App**, apply **"Free shipping"**.  

**Observations from H02:**  
- **b** (Membership: "Member") and **c** (Order channel: "App") are both true.  
- These facts align with the correct label "Free shipping" in this case.  

**Unresolved Alternatives:**  
- The conditions may not explicitly exclude other promotions (e.g., "CNY 20 off" or "Double points") if other facts are involved.  
- No evidence yet confirms whether **a** (first order), **d** (subtotal ≥ 200), or **f** (weekend order) are tied to other promotions.  

**Instance-Specific Guidance:**  
Prioritize checking **b** and **c** first, as their truth in H02 directly triggered "Free shipping". If both are true, apply "Free shipping" unless another condition (e.g., **d** and **e**) is explicitly prioritized.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
Observations establish:  
- `a` (first order) is **true**  
- `b` (membership is "Member") is **false** (customer is "Regular customer")  
- `c` (placed via app) is **false** (placed via Website)  
- `d` (subtotal ≥ CNY 200) is **false** (CNY 86)  
- `e` (includes store-brand item) is **true**  
- `f` (placed on weekend) is **false** (Wednesday)  

**Untested possibilities**:  
- No condition explicitly tested for `a AND e` (first order + store-brand item) → "Double points" was submitted but ruled out.  
- Conditions involving `e` (store-brand item) may require additional facts (e.g., `d` or `f`) to trigger promotions.  

**Evidence rules out**:  
- "Double points" is invalid here (feedback confirms this).  
- Conditions relying on `b` (membership) or `c` (app) are false.  

**Guidance**:  
Check if any condition combines `e` (store-brand item) with other facts (e.g., `d` or `f`). If no such condition applies, default to "No promotion".  

**Unresolved alternatives**:  
- Could a condition involving `a AND e` exist but be overridden by another rule?  
- Is "Free shipping" or "CNY 20 off" triggered by untested combinations?  

**Cite**: Feedback from H03 invalidates "Double points" as a valid label for this case.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Future Cases
**Observations:**  
- This order has **2 prior completed orders** (so `a = false`).  
- Membership status is **"Regular customer"** (so `b = false`).  
- Order was placed via **"Website"** (so `c = false`).  
- Merchandise subtotal is **CNY 86** (so `d = false`).  
- **No store-brand items** (so `e = false`).  
- Order day is **Wednesday** (so `f = false`).  

**Conclusion:**  
All six facts (`a`–`f`) are **false**, so **none of the three conditions** can be satisfied. The **default promotion** ("No promotion") must apply.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels is not fully specified, but this case confirms that **"CNY 20 off"** is **not** valid when all conditions fail.  
- Future cases must verify whether **any** of the three conditions (using combinations of `a`–`f`) are true before applying non-default promotions.  

**Instance-Specific Guidance:**  
If all six facts are false, **always default to "No promotion"**. Avoid assuming any condition is met unless explicitly supported by the facts.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the merchandise subtotal is ≥ CNY 200 (fact `d`), a promotion applies. This overrides the default "No promotion."  

**Observations:**  
- Fact `d` is true (CNY 218 subtotal).  
- All other facts (`a`, `b`, `c`, `e`, `f`) are false.  
- The submitted label "No promotion" is incorrect, confirming that a promotion applies.  

**Unresolved Alternatives:**  
- The specific promotion (e.g., "CNY 20 off," "Free shipping," or "Double points") cannot be determined from this case alone.  
- The three conditions in the task structure are not fully disclosed, but one must involve fact `d` to trigger a promotion here.  

**Instance-Specific Guidance:**  
Always check if fact `d` (subtotal ≥ CNY 200) is true, as it directly triggers a promotion. Do not default to "No promotion" if this fact holds.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance H06

**Observation**:  
In H06, the correct label was **"Double points"** when the customer had **no prior orders** (a), was a **Member** (b), and placed the order on a **Saturday** (f). The order was placed via the **Website** (¬c), the subtotal was **< CNY 200** (¬d), and the products were **Third-party brands only** (¬e).

**Established Rule**:  
If the customer is a **first-time order** (a) and a **Member** (b), **regardless of other factors**, the promotion **"Double points"** is applied. This is supported by the correct submission in H06, where a and b were true, and the label matched.

**Untested Possibilities**:  
- Whether **order day** (f) or **order channel** (c) influence the promotion in other scenarios.  
- Whether **"Double points"** is also triggered by **a AND f** (first order + weekend) or **b AND f** (member + weekend) alone.  

**Unresolved Alternatives**:  
- The conditions may prioritize **a AND b** over other combinations, but this cannot be confirmed without additional data.  
- Other labels (e.g., **CNY 20 off**, **Free shipping**) might apply if different conditions (e.g., d or e) are met in future cases.  

**Guidance for Future Cases**:  
- If **a** (first order) and **b** (Member) are both true, apply **"Double points"** unless contradicted by later conditions.  
- Monitor if **order day** (f) or **order channel** (c) affect promotions in other observations.  

**Cited Trajectory**: H06.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
- **Observations**:  
  - The customer is a first-time order (a = true) and a "Member" (b = true).  
  - The order was placed via the app (c = true) and has a subtotal ≥ CNY 200 (d = true).  
  - No store-brand items (e = false) and placed on a weekday (f = false).  
- **Inference**:  
  - The promotion "Free shipping" was incorrectly applied. The conditions a (first order) and b (member) likely trigger "Double points" instead.  
  - The correct promotion is **"Double points"** when a and b are true, not "Free shipping."  
- **Unresolved Alternatives**:  
  - The exact logic for "Free shipping" remains unclear (e.g., whether it requires e or f).  
  - Other combinations (e.g., c + d for "CNY 20 off") may still be valid for different cases.  

**Guidance for Future Cases**:  
If a customer is a first-time order (a = true) and a "Member" (b = true), prioritize **"Double points"** over "Free shipping" unless additional conditions (e.g., e or f) override it.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
- **Observations**: The order has a subtotal of CNY 86 (fact d is false), was placed via the website (fact c is false), and includes a store-brand item (fact e is true) on a Saturday (fact f is true). The customer is a member with no prior orders (facts a and b are true).  
- **Condition Evaluation**:  
  - Condition 1: `(c AND e)` → false (c is false).  
  - Condition 2: `(d AND f)` → false (d is false).  
  - Condition 3: `(a AND b AND c)` → false (c is false).  
  - **Default Applied**: "No promotion" (all conditions false).  
- **Untested Possibilities**: Other condition combinations (e.g., `(e AND f)` or `(a AND b)`) could trigger promotions but were not tested here.  
- **Evidence Rules Out**: Promotions requiring `c` (app channel) or `d` (subtotal ≥ CNY 200) are inapplicable.  
- **Future Guidance**: If `c` or `d` are true, promotions may apply. Otherwise, check if `(e AND f)` or `(a AND b)` are used in conditions.  

**Instance-Specific Skill**:  
If all three conditions involve facts that are false in this case (e.g., `c`, `d`, or combinations with `c`), the default "No promotion" will apply.
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill for Instance H09:**

If the order is placed through the app (`c = true`), then the promotion **"Double points"** applies. This is supported by the correct submission in H09, where `order_channel = "App"` (i.e., `c = true`) and the promotion was correctly labeled as **"Double points"**. 

**Unresolved Alternatives:**  
Other conditions (e.g., `d = true` or `e = true`) might also trigger **"Double points"** depending on the order of evaluation, but this instance confirms that `c = true` is a sufficient condition. The exact order of conditions is not specified, so alternative mappings (e.g., `d` or `e` as the first true condition) remain possible.  

**Instance-Specific Guidance:**  
In future cases where `c = true`, prioritize **"Double points"** unless a higher-priority condition (e.g., `d` or `e`) is explicitly defined to override it.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the customer's first order (a) and merchandise subtotal ≥ CNY 200 (d), apply **"CNY 20 off"**.  
- **Supporting trajectory:** H10 confirms this rule (a=true, d=true → "CNY 20 off").  
- **Untested possibilities:** Other combinations (e.g., b + f for "Free shipping") remain unverified in this case.  
- **Ruled out:** Conditions relying on c (app placement) or e (store-brand item) do not apply here (c=false, e=false).  

**Instance-specific guidance:** Prioritize checking for (a AND d) first. If false, evaluate other conditions. Default to "No promotion" if all fail.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill for Instance H11**  
If an order includes a store-brand item **and** was placed on a weekend (facts **e** and **f**), the promotion is **"Free shipping"** rather than **"CNY 20 off"**.  

**Observations:**  
- **e** (store-brand item) and **f** (weekend order) are **true** in this case.  
- The submitted label **"CNY 20 off"** was **incorrect**, ruling out that promotion for this combination of facts.  
- The correct promotion likely maps to **e AND f** (e.g., "Free shipping"), as other conditions (e.g., **d** or **c**) are **false**.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., whether **e AND f** → "Free shipping" or another label) is not fully confirmed by this single example.  
- Other combinations (e.g., **e OR f**) could also apply but remain untested.  

**Future Guidance:**  
Prioritize checking **e AND f** for "Free shipping" when both are true. Avoid assuming "CNY 20 off" applies if **d** (subtotal ≥ CNY 200) or **c** (app order) are false.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the order is placed via the app (`c`), includes a store-brand item (`e`), and was placed on a weekend (`f`), then **"Free shipping"** is applied.  

**Observations from H12:**  
- `c` (App), `e` (store-brand item), and `f` (Saturday) are all **true**.  
- These facts match the condition that triggers "Free shipping".  
- Other conditions (e.g., `a`, `d`, `b`) are **not used** here, as this condition is evaluated first.  

**Unresolved Alternatives:**  
- It is unclear whether other combinations (e.g., `a` + `d` or `b` alone) might also trigger promotions, but they were not tested in this case.  
- The exact ordering of conditions and their mappings to labels remains partially inferred.  

**Instance-Specific Guidance:**  
For future cases with `c`, `e`, and `f` all true, prioritize "Free shipping" unless overridden by a higher-priority condition.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
For this instance, the promotion is determined by the order of conditions:  
- **Condition 1:** If the customer is a **Member** and placed the order via the **App** (facts **b** and **c**), apply **"Double points"**.  
- **Condition 2:** If the subtotal is ≥ CNY 200 (**d**), apply **"CNY 20 off"**.  
- **Condition 3:** If the order was placed on **Saturday/Sunday** (**f**), apply **"Free shipping"**.  
- **Default:** **"No promotion"**.  

**Observations from H13:**  
- The customer is a **Member** (b = true) and used the **App** (c = true), satisfying **Condition 1**.  
- This overrides **Condition 2** (d = true) and **Condition 3** (f = true), making **"Double points"** the correct label.  
- The submitted **"CNY 20 off"** is incorrect because **Condition 1** takes precedence.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether **d** or **f** precedes **b/c**) is not fully confirmed. However, **b/c** being true in H13 rules out **d** as the first applicable condition.  
- **Trajectory IDs:** H13 confirms **b/c** > **d/f** in priority.  

**Future Guidance:**  
Prioritize **b/c** (Member + App) first. If false, check **d** (subtotal ≥200), then **f** (weekend). Default to **"No promotion"** if all fail.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance H14

**Observations:**
- When **d (merchandise subtotal ≥ CNY 200)** and **e (includes store-brand item)** are both true, the promotion applied is **"Double points"** (confirmed by correct feedback).
- This aligns with **Condition 1** being the first true condition in the evaluation order.

**Untested Possibilities:**
- Other combinations of facts (e.g., **f + c** or **b + a**) may map to different promotions, but this instance does not test them.

**Unresolved Alternatives:**
- The exact structure of the three conditions and their corresponding labels is not fully determined by this single example. Further data would be needed to confirm mappings for other conditions.

**Instance-Specific Guidance:**
- For future cases where **d and e** are true, apply **"Double points"** unless a higher-priority condition is met.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
### Skill Induction for Instance H15

**Observations:**
- **True facts:** a (first order), c (app), f (weekend)
- **False facts:** b (not "Member"), d (subtotal < 200), e (no store-brand item)

**Condition Analysis:**
- At least one of the three conditions must be true (since feedback invalidates "No promotion").
- The true facts **a**, **c**, and **f** are critical. If any condition includes **a** (first order), **c** (app), or **f** (weekend), it would trigger a promotion.

**Untested Possibility:**
- The promotion could be **"Free shipping"** (if condition includes **f**), **"Double points"** (if condition includes **a** or **c**), or **"CNY 20 off"** (unlikely due to low subtotal).

**Evidence Rules Out:**
- "No promotion" is incorrect, so conditions involving **a**, **c**, or **f** must be true.

**Instance-Specific Guidance:**
- Future cases with **a**, **c**, or **f** true should prioritize these in condition checks before defaulting to "No promotion".
- Unresolved alternatives: The exact mapping of conditions to labels (e.g., whether **a** maps to "Double points" or **f** maps to "Free shipping") remains ambiguous without explicit condition definitions.
```

**Cited Trajectory ID:** H15
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16**  
When a customer places their first order (a) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion is **"Double points"**.  

**Observations from Trajectory H16**:  
- `a` is **true** (prior_completed_orders = 0).  
- `d` is **true** (subtotal = 218 CNY).  
- Other facts (`b`, `c`, `e`, `f`) are **false**, ruling out promotions tied to membership, app usage, store-brand items, or weekend orders.  

**Untested Possibilities**:  
- Whether `a` alone or `d` alone could independently trigger "Double points" (requires more data).  
- Whether other combinations (e.g., `a` + `e`) might also apply in different cases.  

**Guidance for Future Cases**:  
- Prioritize conditions combining `a` and `d` for "Double points".  
- If `a` or `d` is false, check other conditions (e.g., `b` + `c` for "CNY 20 off", `e` + `f` for "Free shipping").  
- Default to "No promotion" if none of the three conditions are met.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the order includes a store-brand item (fact e is true), the first condition is satisfied, triggering the promotion "Free shipping". This overrides the default "No promotion" even if other facts (like d or f) are false.  

**Observations:**  
- The order includes a store-brand item (e = true), which satisfies the first condition.  
- Other facts (a, b, c, d, f) are false, but the presence of e alone is sufficient.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully determined, but e being true in this case confirms that the first condition is tied to e.  
- Other conditions (e.g., involving d or f) remain untested here.  

**Instance-Specific Guidance:**  
Prioritize checking for the presence of a store-brand item (e) first, as it directly triggers "Free shipping" in this case.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
When `a` (first order) and `d` (subtotal ≥ CNY 200) are both true, the applicable promotion is **"Double points"**, not "Free shipping."  

**Key Observations**:  
- The order meets `a` (prior orders = 0) and `d` (subtotal = CNY 218).  
- `e` (store-brand item) is true but not part of the condition triggering "Free shipping" in this case.  
- The submitted "Free shipping" was incorrect because the conditions for that promotion were not met (e.g., no evidence of `f` [weekend] or `c` [app channel]).  

**Unresolved Alternatives**:  
- The exact mapping of conditions to promotions (e.g., which combination triggers "CNY 20 off" or "Free shipping") remains unclear. Further data would clarify these relationships.  

**Trajectory ID**: H18  
**Guidance**: Prioritize conditions involving `a` and `d` for "Double points" when applicable. Avoid assuming "Free shipping" unless `c` or `f` are explicitly true.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
When **a (first order)**, **b (Member)**, and **c (app order)** are all true, the promotion is **"Double points"**, not **"CNY 20 off"**.  

**Evidence**:  
- Trajectory H19 confirms that **a, b, c** are true, but **d, e, f** are false.  
- The submitted label **"CNY 20 off"** was incorrect, ruling out that promotion for this combination of facts.  
- The correct promotion must map to the first true condition, which is **a AND b AND c**.  

**Unresolved Alternatives**:  
- Other conditions (e.g., involving **d** or **f**) are untested here but may apply in different scenarios.  
- The exact mapping of conditions to labels (e.g., whether **a AND b AND c** → "Double points") is inferred from feedback, not explicitly stated.  

**Future Guidance**:  
For orders with **a, b, c** true, apply **"Double points"** unless contradicted by other conditions.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
**Skill for Instance H20:**

If the customer is a **Member** and placed the order through the **App**, apply **"Double points"**.

**Observations:**
- In H20, facts **b** (Member) and **c** (App) are true.
- The correct promotion was **"Double points"**, indicating that the first condition likely checks for **b AND c**.
- Other facts (a, d, e, f) are false here, ruling out promotions tied to those conditions.

**Unresolved Alternatives:**
- The exact structure of the three conditions is not fully determined, but **b AND c** is confirmed as a valid trigger for "Double points".
- Other conditions (e.g., involving d, e, or f) remain untested in this case.
```
</trajectory_skill>