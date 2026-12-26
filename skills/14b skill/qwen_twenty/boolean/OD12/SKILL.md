<trajectory_skill id="H01">


**Skill for Instance H01**  
- **Observations**:  
  - Conditions `a` (first order), `b` (Member), and `c` (App) are all **true**.  
  - `d` (subtotal ≥ 200) is true, but `e` (store-brand item) is **false**, and `f` (weekend) is **false**.  
  - Submitted label "Free shipping" was **incorrect**.  

- **Inference**:  
  - The first condition likely checks **a AND b AND c** → "Double points" (as all are true here).  
  - "Free shipping" likely requires **d AND e** (subtotal ≥ 200 **and** store-brand item), which is **false** here (e is false).  
  - The default promotion (if all conditions fail) is likely "No promotion."  

- **Unresolved Alternatives**:  
  - The exact structure of the three conditions is unclear, but `a AND b AND c` likely maps to "Double points."  
  - The rule for "Free shipping" may require **d AND e**, which is unmet here.  

**Future Guidance**:  
If `a`, `b`, and `c` are all true, apply "Double points" first. Only apply "Free shipping" if **d AND e** are both true.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When a customer is a **Member** (b) **and** placed the order through the **App** (c), the promotion applied is **"CNY 20 off"**. This is supported by trajectory **H02**, where these two facts were true, and the correct label was "CNY 20 off".  

**Unresolved Alternatives:**  
- The conditions for "Double points" or "Free shipping" remain untested in this case, as their required facts (e.g., subtotal ≥ CNY 200, store-brand item, weekend order) were false.  
- The exact structure of the three conditions is inferred from this example, but other combinations of facts could theoretically apply in different scenarios.  

**Instance-Specific Guidance:**  
- Prioritize checking **b (Membership)** and **c (App channel)** first, as their combination directly maps to "CNY 20 off" in this instance.  
- If both are true, apply "CNY 20 off" unless overridden by a higher-priority condition (not observed here).
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
- **Observations**:  
  - Conditions (b: Member, c: App, d: ≥CNY200) are all true.  
  - Conditions (e: store-brand, f: weekend) are also true.  
  - The submitted label "Free shipping" was incorrect, confirming that the first applicable condition (not the second) determines the promotion.  

- **Provisional Rule**:  
  If **(Member AND App AND subtotal ≥ CNY200)** is true, apply **"CNY 20 off"** (Condition 1). This takes precedence over later conditions, even if they are also true.  

- **Unresolved Alternatives**:  
  The exact structure of the three conditions is unknown, but Condition 1 likely prioritizes membership, app usage, and subtotal. Other combinations (e.g., store-brand + weekend) may map to "Free shipping" but are evaluated **after** Condition 1.  

- **Instance-Specific Guidance**:  
  Always check if **Condition 1 (b ∧ c ∧ d)** is true first. If so, select **"CNY 20 off"** regardless of other true conditions.  

**Supporting Trajectory ID**: H03 (incorrect submission of "Free shipping" confirms Condition 1 override).
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
**Provisional Skill:**  
If the customer's first order (a) **AND** merchandise subtotal ≥ CNY 200 (d), apply **"CNY 20 off"**.  

**Supporting Evidence:**  
- Trajectory H04 confirms this rule:  
  - `prior_completed_orders = 0` (a = true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d = true)  
  - Label "CNY 20 off" was correct.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., a + b + d) also trigger "CNY 20 off"? Not ruled out.  
- The role of membership status (b) in other conditions remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking conditions involving (a) and (d) first for "CNY 20 off."  
```
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
When evaluating promotions, prioritize conditions that combine membership and order channel first. In this case, the customer is a **Member** (b) and placed the order via the **App** (c), which together trigger a promotion (likely "Double points"). The presence of a store-brand item (e) and weekend order (f) are secondary but do not override earlier conditions.  

**Observations:**  
- **b (Member)** and **c (App)** are true, satisfying a condition that maps to "Double points."  
- The submitted "No promotion" is incorrect because the first true condition (b AND c) applies.  
- **Unresolved:** The exact mapping of conditions to promotions (e.g., "Double points" vs. "CNY 20 off") is not explicitly defined, but the priority of conditions ensures the correct label is not "No promotion."  

**Future Guidance:**  
Check for **Member + App** combinations first, as they likely trigger "Double points." If false, evaluate **store-brand + weekend** (e AND f) for "Free shipping" or other options. Default to "No promotion" only if all conditions fail.  

**Trajectory IDs:** H05 (incorrect submission).
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
When the customer's first order (a), placed via the app (c), and with a subtotal ≥ CNY 200 (d), the first applicable condition is **a AND c** (first order + app), which triggers **"Double points"**. The submitted "CNY 20 off" is incorrect because it corresponds to a different condition (likely **d** alone or **d AND e**, which is false here).  

**Instance-specific guidance:**  
- **True facts:** a, c, d  
- **False facts:** b, e, f  
- **Correct promotion:** "Double points" (Condition 1: a AND c)  
- **Unresolved alternatives:** The exact mapping of conditions to labels remains ambiguous without explicit rules, but "CNY 20 off" is ruled out here.  

**Trajectory support:**  
- This conclusion aligns with the feedback (submitted "CNY 20 off" is incorrect) and the observed facts.
</trajectory_skill>

<trajectory_skill id="H07">


**Provisional Skill for Instance H07**  
- **Observation**: When `membership_status = "Member"` (fact **b** is true), the promotion is **"CNY 20 off"** (confirmed by correct submission in H07).  
- **Inference**: The first evaluated condition likely checks for **b** alone, mapping to **"CNY 20 off"**.  
- **Unresolved Alternatives**: Other conditions (e.g., involving `d`, `e`, or `f`) may override this if they apply, but no conflicting evidence exists in this case.  
- **Guidance**: Prioritize **"CNY 20 off"** when `b` is true, unless another condition (e.g., `d` or `e`) is met first.  

**Cited Trajectory**: H07 (b = true, others false → "CNY 20 off" correct).
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
- **Observations**:  
  - The order is the customer's first (a = true), subtotal ≥ CNY 200 (d = true), and includes a store-brand item (e = true).  
  - The customer is a "Member" (b = true), but the order was placed via the **Website** (c = false), and on **Saturday** (f = true).  

- **Condition Evaluation**:  
  - **Condition 1**: `a AND d` → **True** (first order + subtotal ≥ 200). This triggers **"CNY 20 off"**.  
  - **Condition 2** and **Condition 3** are irrelevant since Condition 1 is true.  

- **Error in Submission**:  
  - The submitted label **"Free shipping"** was incorrect because **Condition 1** (a AND d) takes precedence.  

- **Unresolved Alternatives**:  
  - No evidence rules out other condition mappings (e.g., `b AND e` for "Double points"), but **Condition 1** is the first applicable rule.  

**Guidance for Future Cases**:  
Prioritize checking `a AND d` (first order + subtotal ≥ 200) first, as it directly triggers **"CNY 20 off"**. Avoid assuming "Free shipping" unless `c OR f` is the first true condition.  

**Supporting Trajectory ID**: H08.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09:**
- **Observations:**  
  - Membership status is "Member" (b = true).  
  - Order placed on Saturday (f = true).  
  - Prior orders exist (a = false).  
  - Order channel is Website (c = false).  
  - Subtotal < CNY 200 (d = false).  
  - No store-brand items (e = false).  

- **Condition Evaluation:**  
  The first true condition is **b AND f** (Member + weekend order), which maps to **"Double points"**.  

- **Unresolved Alternatives:**  
  Other conditions (e.g., d AND e, c AND a) are false, so they are excluded. The default ("No promotion") is also excluded.  

- **Instance-Specific Guidance:**  
  For future cases where **b = true** and **f = true**, apply **"Double points"**. Do not assume the default unless all conditions fail.  

**Cited Trajectory ID:** H09 (incorrect submission of "No promotion" despite valid b + f condition).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
When an order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item, the promotion is **"Free shipping"**, not "CNY 20 off".  

**Evidence**:  
- Trajectory H10: `d` (subtotal ≥ 200) and `e` (store-brand item) are both true.  
- The submitted label "CNY 20 off" was incorrect, implying the promotion prioritizes "Free shipping" over "CNY 20 off" when both `d` and `e` are met.  

**Unresolved Alternatives**:  
- The exact condition ordering (e.g., whether `d AND e` precedes `a AND d`) is unclear.  
- Other conditions (e.g., `f` or `a`) might still apply if `d AND e` is not the first true condition.  

**Guidance**:  
Prioritize promotions that combine `d` (subtotal ≥ 200) and `e` (store-brand item) first. If `d AND e` is true, "Free shipping" overrides "CNY 20 off" or "Double points" unless explicitly ruled out by condition ordering.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When the customer is a **Member** and placed the order via the **App**, the promotion is **"CNY 20 off"**, as observed in trajectory H11. This aligns with the condition `(b AND c)` being true. Other combinations (e.g., `a AND f`) may trigger different promotions, but this specific rule is supported by the example.  

**Unresolved Alternatives:**  
- It is unclear whether `a` (first order) or `f` (weekend) are part of other conditions, as they were not tested in this case.  
- The exact ordering of conditions and their labels must be confirmed with additional examples.  

**Instance-Specific Guidance:**  
Prioritize checking if the customer is a **Member** and used the **App** first, as this combination directly maps to **"CNY 20 off"** based on the provided feedback.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
Check for the following conditions in order:  
1. **First order (a) AND membership is "Member" (b)** → Apply "Double points" if true.  
2. **Order via app (c) AND subtotal ≥ CNY 200 (d)** → Apply "CNY 20 off" if true.  
3. **Includes store-brand item (e) AND placed on weekend (f)** → Apply "Free shipping" if true.  

**Observations from H12:**  
- a is **true** (first order), but b is **false** (membership is "Regular customer"), so condition 1 fails.  
- c and d are **false** (website, subtotal < 200), so condition 2 fails.  
- e is **true** (store-brand item), but f is **false** (Wednesday), so condition 3 fails.  
- **Default "No promotion"** applies.  

**Unresolved Alternatives:**  
- The mapping of conditions to labels ("Double points," etc.) is not explicitly confirmed here.  
- No evidence yet rules out other possible condition-label mappings.  

**Instance-Specific Guidance:**  
Prioritize checking the three conditions in sequence. If all fail, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
If the customer is a first-time order (a) **AND** a member (b), apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms that **a (first order)** and **b (member)** are true, and the correct promotion is **"CNY 20 off"**.  
- The order channel (c: Website) and merchandise subtotal (d: <200) are false, and **f (Saturday)** is true but not required for this condition.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving **f** or **e**) are untested in this case but could apply in different scenarios.  
- The exact order of conditions (which is evaluated first) is not fully specified here, but the feedback confirms this rule holds for this instance.  

**Instance-Specific Guidance:**  
Prioritize checking **a AND b** for **"CNY 20 off"** when both are true. If false, proceed to evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
**Skill for Instance H14:**
- **Observation:** When `a` (first order) and `b` (Member) are both true, the promotion is **"Double points"**, not "No promotion".
- **Evidence:** The submitted "No promotion" was incorrect, and `a` and `b` are true here. This rules out "No promotion" as the default.
- **Unresolved Alternatives:** The exact mapping of conditions to labels remains ambiguous without explicit condition definitions. However, the presence of `a` and `b` strongly suggests "Double points" as the correct label.
- **Guidance:** Prioritize conditions involving `a` and `b` (first order + membership) for "Double points" when applicable. Avoid defaulting to "No promotion" unless all three conditions are explicitly false.
```
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **Free shipping**.  

**Observations from H15:**  
- `c` (app) and `d` (subtotal ≥ 200) are both **true**, triggering "Free shipping."  
- `e` (store-brand item) is **false** (third-party brands), so conditions involving `e` are irrelevant here.  
- `a` (first order) and `b` (Member) are **false** (prior orders = 2, status = Regular customer).  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `e` or `f`) may apply in different cases but are not tested here.  
- The exact structure of the three ordered conditions remains partially unknown.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` for "Free shipping" when applicable.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16:**

- **Observations:**  
  - `b` (Membership: "Member") is **true**.  
  - `d` (Subtotal ≥ CNY 200) is **true**.  
  - `f` (Order on Saturday/Sunday) is **true**.  

- **Provisional Rule:**  
  If **`b` AND `d`** (Member + Subtotal ≥ CNY 200), apply **"CNY 20 off"**.  

- **Unresolved Alternatives:**  
  - The role of `f` (weekend) and other facts (e.g., `c`, `e`) in other conditions remains untested.  
  - No evidence yet confirms whether `f` alone or in combination with other facts triggers a different promotion.  

- **Supporting Trajectory:**  
  - Confirmed by **H16** (correct submission: "CNY 20 off" when `b` and `d` were true).  

**Future Guidance:**  
Prioritize checking **`b` AND `d`** first for "CNY 20 off". If false, evaluate other conditions involving `f` or other facts.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17**  
If the customer's first order (a) is true, apply **"Double points"** promotion.  

**Observations**:  
- In H17, **a** (first order) was true, and the correct promotion was "Double points".  
- The three conditions must include **a** as the first evaluated condition, as it triggered the label.  
- Other conditions (e.g., **c** and **d** for "CNY 20 off" or **e** and **f** for "Free shipping") were not evaluated due to the early match on **a**.  

**Unresolved Alternatives**:  
- The exact order of the three conditions (e.g., whether **a** was first) is inferred from the feedback. Other condition orders (e.g., **c** and **d** first) are not ruled out but are inconsistent with the correct label here.  
- No evidence yet confirms whether **a** is the only condition for "Double points" or if other combinations (e.g., **a** and **b**) could also apply.  

**Future Guidance**:  
Prioritize checking **a** (first order) first when evaluating promotions. If true, apply "Double points" immediately.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill for Instance H18:**

- **Observations:**  
  The order was placed via the app (`c = true`) and the merchandise subtotal was ≥ CNY 200 (`d = true`). These two facts triggered the "CNY 20 off" promotion.  

- **Confirmed Rule:**  
  If `c AND d` are true, apply **"CNY 20 off"**.  

- **Unresolved Alternatives:**  
  Other combinations (e.g., `f AND e`, or `a AND b`) are untested in this case but remain plausible for other scenarios.  

- **Evidence Rules Out:**  
  Conditions relying on `b` (membership = "Member") or `e` (store-brand item) are excluded here, as both were false.  

**Future Guidance:**  
Prioritize checking `c AND d` first for "CNY 20 off". If false, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Instance H19**  
- **Observations**:  
  - The customer is a **Member** (b = true) and placed the order via the **App** (c = true).  
  - The **merchandise subtotal** is **CNY 86** (d = false), and no **store-brand items** (e = false).  
  - The **submitted label** "Free shipping" was **incorrect**, implying the promotion is not triggered by conditions involving **d**, **e**, or **f**.  

- **Inferred Condition**:  
  The promotion **"CNY 20 off"** applies when **b (Member)** and **c (App)** are true, **not** "Free shipping".  

- **Unresolved Alternatives**:  
  - Other conditions (e.g., **d** or **a**) are untested here but may apply in different cases.  
  - The exact structure of the three ordered conditions remains partially unknown.  

- **Guidance for Future Cases**:  
  Prioritize **b AND c** as a trigger for **"CNY 20 off"**. Avoid assuming **d** or **e** are required for "Free shipping" in similar scenarios.  

**Cited Trajectory**: H19 (incorrect "Free shipping" submission).
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
When an order is placed via the app (`c = true`) and includes a store-brand item (`e = true`), the first applicable condition is **`c AND e`**, triggering **"Double points"**. This overrides the default "No promotion" even if other conditions (like `f`) are also met.  

**Observations from H20:**  
- `c` (app) and `e` (store-brand item) are both true → **Condition 1** applies.  
- The submitted "No promotion" is incorrect because **"Double points"** is the correct label.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully determined, but `c AND e` is strongly supported by H20’s feedback.  
- Other conditions (e.g., `f` alone or `d OR f`) remain untested in this case.  

**Future Guidance:**  
Prioritize checking if `c` and `e` are both true first. If so, apply **"Double points"** immediately. Only evaluate other conditions if this one is false.
</trajectory_skill>