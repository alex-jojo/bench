<trajectory_skill id="H01">


**Skill:**  
When an order is the customer's first (a), placed via the app (c), has a subtotal ≥ CNY 200 (d), and includes a store-brand item (e), but the customer is not a "Member" (b is false) and not placed on a weekend (f is false), **no promotion** applies. This aligns with the default outcome observed in H01.  

**Unresolved Alternatives:**  
- Conditions involving `b` (e.g., "Double points" for members) or `f` (e.g., "Free shipping" for weekend orders) are untested here.  
- The exact structure of the three conditions remains unspecified, but this trajectory confirms that `a`, `c`, `d`, and `e` alone are insufficient to trigger a promotion without `b` or `f`.  

**Instance-Specific Guidance:**  
Focus on `b` and `f` as critical differentiators for promotions. If either is true, re-evaluate the conditions. Otherwise, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02:**

- **Observations:**  
  - `a` (first order) is **true** (prior orders = 0).  
  - `b` (membership is "Member") is **false** (status = "Regular customer").  
  - `c` (app channel) is **false** (order via Website).  
  - `d` (subtotal ≥ CNY 200) is **false** (CNY 86).  
  - `e` (store-brand item) is **true**.  
  - `f` (weekend order) is **true** (Saturday).  

- **Untested Possibilities:**  
  - A promotion might depend on **`e AND f`** (store-brand item + weekend order), which is **true** here. This could map to "CNY 20 off" or "Free shipping" instead of "Double points."  

- **Ruled-Out Possibility:**  
  - A promotion based solely on **`a`** (first order) is **unlikely**, as the submission of "Double points" (which might map to `a`) was **incorrect**.  

- **Unresolved Alternatives:**  
  - The conditions could involve **`e OR f`** (store-brand or weekend), but this is not confirmed.  
  - The default "No promotion" might apply if all conditions fail, but `e` and `f` are both true, so this is **unlikely**.  

**Guidance for Future Cases:**  
If `e` and `f` are true, prioritize promotions tied to **store-brand items and weekend orders** (e.g., "CNY 20 off" or "Free shipping") over "Double points." Avoid assuming `a` alone triggers promotions.  

**Supporting Trajectory ID:** H02.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item (conditions `d` and `e`), apply **"CNY 20 off"**. This was confirmed by trajectory H03, where these facts were true and the correct label was "CNY 20 off".  

**Unresolved Alternatives:**  
- Other conditions (e.g., `a` and `b` for "Double points") might also apply in different cases, but they were not triggered here.  
- The order of conditions is critical; if `d` and `e` are not the first evaluated, this rule may not activate.  

**Instance-Specific Guidance:**  
Prioritize checking for `d` and `e` first, as their truth in H03 directly led to the "CNY 20 off" promotion.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
- **Observations**:  
  - The order is the customer's first (a = true).  
  - The customer is a "Regular customer" (b = false).  
  - The order was placed via the app (c = true).  
  - The subtotal is below CNY 200 (d = false).  
  - The order includes a store-brand item (e = true).  
  - The order was placed on a weekday (f = false).  

- **Inferred Condition Logic**:  
  The first true condition likely evaluates **a (first order)**, which maps to **"Double points"**. The submitted label **"CNY 20 off"** was incorrect because it corresponds to a later condition (e.g., c or e) that was not the first to trigger.  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to promotions (e.g., whether "Double points" is tied to a single fact or a combination) remains ambiguous.  
  - The role of **e (store-brand item)** and **c (app)** in other conditions is untested but could influence secondary promotions.  

- **Instance-Specific Guidance**:  
  Prioritize **a (first order)** as the primary trigger for **"Double points"**. Avoid assuming "CNY 20 off" applies unless **d (subtotal ≥ CNY 200)** or **b (Member)** is true.  

**Cited Trajectory**: H04 (incorrect submission of "CNY 20 off" despite a = true).
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the order was placed on **Saturday or Sunday** (fact `f` is true), the promotion applied is **"Free shipping"**, regardless of other conditions. This overrides earlier conditions (e.g., first order, app purchase, membership).  

**Observations:**  
- **Trajectory H05** confirms `f` (Saturday) is true, triggering the third condition (mapped to "Free shipping").  
- The submitted label "Double points" incorrectly assumes the first condition (likely tied to `a`, `b`, and `c`) applies, but the correct promotion is "Free shipping" due to `f`.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") remains ambiguous. However, `f` being true definitively triggers "Free shipping" in this case.  

**Guidance for Future Cases:**  
Prioritize checking the **order day** (`f`) first if it is true, as it directly maps to "Free shipping". Only evaluate other conditions if `f` is false.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
When a customer is a **Member** (b), places an order via the **App** (c), and has a merchandise subtotal ≥ CNY 200 (d), but the order **does not include a store-brand item** (¬e) and was **not placed on the weekend** (¬f), the conditions for all three promotions fail. This leads to the **default "No promotion"** being applied.  

**Observations from H06:**  
- **b, c, d** are true, but **e, f** are false.  
- No promotion condition is satisfied (e.g., "store-brand + weekend" for free shipping, "app + member" for CNY 20 off, or "subtotal ≥ 200" for double points).  
- **Unresolved alternatives:** The exact structure of the three conditions is unknown, but this case confirms that **b ∧ c ∧ d** alone is insufficient to trigger a promotion without additional factors (e.g., e or f).  

**Future Guidance:**  
Check if any of the three conditions explicitly require **e** or **f** to be true. If not, "No promotion" is valid for this configuration.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07:**

- **Observations:**  
  The order has **prior completed orders** (a = false), **membership status "Member"** (b = true), **placed via app** (c = true), **subtotal ≥ CNY 200** (d = true), **includes store-brand item** (e = true), and **placed on Saturday** (f = true). The submitted label "No promotion" was confirmed correct.

- **Condition Analysis:**  
  The three conditions likely evaluated **a** (false), **¬(b ∧ c)** (false, since b and c are true), and **¬(d ∧ e ∧ f)** (false, since d, e, f are true). All three conditions were false, triggering the default "No promotion."

- **Unresolved Alternatives:**  
  While the above conditions explain the outcome, other combinations (e.g., **a**, **b ∧ d**, **c ∧ e ∧ f**) could also lead to "No promotion" if all are false. However, the evidence rules out conditions that would have been true here (e.g., **b ∧ c** or **d ∧ e ∧ f**).

- **Instance-Specific Guidance:**  
  For future cases, if **a = false**, **b ∧ c = true**, and **d ∧ e ∧ f = true**, the default "No promotion" applies unless the conditions explicitly check for **¬(b ∧ c)** or **¬(d ∧ e ∧ f)**.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the order is not the customer's first (a = false), the customer is a member (b = true) but placed the order via website (c = false), the subtotal is below CNY 200 (d = false), no store-brand items are included (e = false), and the order was placed on a weekend (f = true), then **no promotion** applies. The weekend (f) alone does not trigger any promotion unless paired with **d or e** in Condition 3.  

**Observations:**  
- Trajectory H08 confirms that **Condition 3** (e.g., `(d OR e) AND f`) is false when `d` and `e` are false, even if `f` is true.  
- The correct label ("No promotion") aligns with the **default** when all three conditions fail.  

**Unresolved Alternatives:**  
- The exact structure of Conditions 1–3 remains partially inferred. For example, Condition 2 might require both **b** and **c** (as in H08), but this could vary.  
- Future cases should test whether **f** alone (without d/e) ever triggers a promotion.  

**Instance-Specific Guidance:**  
Prioritize checking **a** (first order) first, then **b AND c** (member + app), then **(d OR e) AND f** (subtotal/store-brand + weekend). If all fail, apply the default.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
For this instance, the three conditions are:  
1. **a AND b** (first order and membership status is "Member")  
2. **c AND d** (app order and subtotal ≥ CNY 200)  
3. **e AND NOT f** (store-brand item and order not on weekend)  

**Observations:**  
- All three conditions are false in this case:  
  - Condition 1: a is true, but b is false (membership is "Regular customer").  
  - Condition 2: c is true, but d is false (subtotal is CNY 86).  
  - Condition 3: e is true, but f is true (order was on Saturday), making **NOT f** false.  

**Unresolved Alternatives:**  
- The exact grouping of facts into conditions is inferred from the outcome. Other groupings (e.g., using **f** in a different condition) might also explain the default, but the evidence rules out conditions that would trigger a promotion here.  

**Instance-Specific Guidance:**  
If an order is placed via the app (c), includes a store-brand item (e), and occurs on a weekend (f), but lacks a membership (b) and has a low subtotal (d), **no promotion** applies unless the conditions explicitly include **e AND NOT f** (which is false here).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
When the three conditions are structured as pairs of facts (e.g., a&e, b&d, c&f) and none of these pairs have both facts true, the default "No promotion" applies. In this case, the true facts (b, e, f) were not paired with their required counterparts (d, a, c), leading to all conditions being false. This establishes that the promotion logic relies on exact fact pairings, and unmet pairs trigger the default.  

**Unresolved Alternatives:**  
Other condition pairings (e.g., b&e, d&f, a&c) might yield different results, but this example confirms the current structure. Future cases must verify fact pairings against the conditions explicitly.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the merchandise subtotal is at least CNY 200 (d), apply **"Free shipping"** regardless of other conditions. This overrides the assumption that "Double points" applies for first-time members (a + b).  

**Observations:**  
- In this case, **d = true** (CNY 218 subtotal), which triggered "Free shipping" (correct label).  
- The submitted "Double points" was incorrect because the first condition (d) took precedence over a + b.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether d is checked before a + b) is not explicitly defined in the task structure.  
- Other combinations (e.g., a + e → "Double points") remain untested here.  

**Instance-Specific Guidance:**  
Prioritize **d** (subtotal ≥ CNY 200) as the first condition if it applies. Do not assume "Double points" for a + b if d is also true.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12**  
If the customer's first order (`a = true`), the promotion is **"Double points"** regardless of other factors. This overrides the default "No promotion" and other conditions.  

**Evidence**:  
- `a = true` (prior orders = 0).  
- Feedback confirms "No promotion" is incorrect, so a condition involving `a` must trigger a promotion.  
- Other facts (`b`, `d`, `e`, `f`) are irrelevant here, as they don’t align with the correct label.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is unclear, but `a` alone suffices to trigger a promotion.  
- Other conditions (e.g., `b` and `c`) might apply in different cases but are not needed here.  

**Future Guidance**:  
Prioritize `a` (first order) as a standalone trigger for "Double points." Do not assume the default unless all conditions are explicitly false.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
- **Observations**:  
  - Condition 1 (`a AND c`) is **true** (first order + app).  
  - Condition 2 (`d AND e`) is **false** (subtotal ≥200 is true, but store-brand item is false).  
  - Condition 3 (`b AND f`) is **false** (non-member + weekday).  
  - Default applies only if all conditions are false.  

- **Provisional Rule**:  
  If the customer is a first-time app user (`a AND c`), **Double points** is applied **before** considering other conditions.  

- **Unresolved Alternatives**:  
  - No evidence yet links `d` (subtotal ≥200) to "Free shipping" or "CNY 20 off" in this instance.  
  - The mapping of conditions to labels (e.g., `d AND e` → "Free shipping") remains untested here.  

- **Instance-Specific Guidance**:  
  Prioritize `a AND c` → **Double points** for first-time app orders. Avoid assuming `d` triggers "Free shipping" without confirming `e` (store-brand item).  

**Supporting Trajectory ID**: H13 (incorrect submission of "Free shipping" confirmed as invalid).
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill for Instance H14:**

- **Observations:**  
  - The order includes a store-brand item (`e = true`) and has a merchandise subtotal ≥ CNY 200 (`d = true`).  
  - These two facts together satisfy the first evaluated condition, which maps to **"Free shipping"**.  

- **Unresolved Alternatives:**  
  - The user incorrectly assumed "CNY 20 off" applied, likely due to the presence of `a = true` (first order) and `c = true` (app purchase). However, the first condition (combining `d` and `e`) takes precedence.  
  - The exact structure of the three conditions is not fully determined, but `d ∧ e` → "Free shipping" is strongly supported by this case.  

- **Instance-Specific Guidance:**  
  - Prioritize conditions involving `d` (subtotal ≥ 200) and `e` (store-brand item) when evaluating promotions.  
  - Avoid assuming "CNY 20 off" applies unless the first condition explicitly includes `a ∧ c` and no higher-priority condition is met.  

**Skill:**  
If an order includes a store-brand item **and** has a merchandise subtotal of at least CNY 200, apply **"Free shipping"** regardless of other facts. This combination (`d ∧ e`) takes precedence over other conditions.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
**Skill for Instance H15**  
When a customer has their **first order (a)**, is a **Member (b)**, and has a **merchandise subtotal ≥ CNY 200 (d)**, the promotion **"Double points"** applies. This overrides the default "No promotion" because the first condition (a AND b AND d) is satisfied. The weekend order (f) and non-app channel (¬c) are irrelevant here.  

**Unresolved Alternative**: The exact structure of the three conditions is not fully determined, but the evidence rules out "No promotion" and supports "Double points" as the correct label. Other promotions (e.g., "Free shipping") may apply in different fact combinations not tested here.
```
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16**  
When an order includes a store-brand item **and** has a merchandise subtotal of at least CNY 200 (facts **d** and **e**), the promotion applied is **"CNY 20 off"**. This combination of facts (d AND e) triggers the first condition, overriding other possibilities.  

**Untested Alternatives**:  
- Whether other conditions (e.g., involving membership status or order day) might also apply if **d** and **e** were false.  
- Whether the order day (Saturday, fact **f**) interacts with other facts in untested conditions.  

**Supporting Trajectory ID**: H16 (correct submission confirms this rule).
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill for Future Cases:**

When a customer is a **Member** and places an order via the **App** (facts **b** and **c** are true), but the order **does not include a store-brand item** (fact **e** is false) and was **not placed on a weekend** (fact **f** is false), the promotion is **"No promotion"** (default) because the conditions for **"Double points"** are not met. 

**Observations from H17:**  
- **b** (Member) and **c** (App) are true, but **e** and **f** are false.  
- The submitted label **"Double points"** was incorrect, confirming that **b** and **c** alone are insufficient to trigger this promotion.  

**Unresolved Alternative:**  
It is unclear whether **"Double points"** could be triggered by other combinations of facts (e.g., **a** or **d**). Further data would be needed to confirm if **"Double points"** requires **e** and **f** or another condition.  

**Instance-Specific Guidance:**  
Always verify if **e** (store-brand item) or **f** (weekend order) are true when **b** and **c** are true, as they may override or negate the **"Double points"** promotion.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
In this instance, the three conditions are structured as:  
1. **(a AND b)** → false (prior orders exist, but membership is true)  
2. **(c AND d)** → false (ordered via app, but subtotal < CNY 200)  
3. **(e AND f)** → false (includes store-brand item, but not placed on weekend)  

All conditions are false, so the default **"No promotion"** applies.  

**Observations:**  
- The customer has prior orders (¬a), is a member (b), and ordered via app (c).  
- Subtotal < CNY 200 (¬d), includes a store-brand item (e), and ordered on a weekday (¬f).  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., which condition corresponds to "Double points" or "Free shipping") is not confirmed.  
- Other condition combinations (e.g., using OR instead of AND) could yield different results, but this trajectory supports the current setup.  

**Instance-Specific Guidance:**  
If all three conditions are false, default to **"No promotion"**. Verify that the conditions use all six facts exactly once.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
For orders with **a = true** (first order), **b = false** (non-member), **c = false** (website purchase), **d = false** (subtotal < CNY 200), **e = false** (no store-brand items), and **f = false** (placed on Wednesday), **no promotion applies**. The incorrect submission of "Free shipping" is invalid because none of the conditions (e.g., subtotal ≥ CNY 200, weekend placement, membership) are met.  

**Unresolved Alternatives**:  
- The exact conditions for "Free shipping" are not fully specified in this case, but it is **not triggered** by the observed facts.  
- Other promotions (e.g., "Double points" or "CNY 20 off") are also untested here.  

**Instance-Specific Guidance**:  
Default to "No promotion" when all three conditions fail, as in this case.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the order is the customer's first (a), the customer is a member (b), and the order was placed via the app (c), but the subtotal is < CNY 200 (¬d), no store-brand items (¬e), and not on the weekend (¬f), then **no promotion** applies.  

**Observations from H20:**  
- All three conditions (likely structured as `a AND d`, `b AND e`, `c AND f`) are false due to ¬d, ¬e, ¬f.  
- Default "No promotion" is correctly applied.  

**Unresolved Alternatives:**  
- Cannot confirm whether conditions like `a AND b` or `c AND d` exist, as they are not tested here.  
- Other combinations (e.g., `a OR b`, `d AND e`) remain unverified.  

**Instance-Specific Guidance:**  
Prioritize checking for conditions involving `d`, `e`, or `f` first, as their absence here triggered the default.
</trajectory_skill>