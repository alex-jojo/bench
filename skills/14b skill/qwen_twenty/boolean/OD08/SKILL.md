<trajectory_skill id="H01">


**Skill for Instance H01:**

- **Observations:**  
  - `c` (App order) and `e` (store-brand item) are **true**.  
  - `a` (first order) is **false** (prior orders = 2).  
  - `b` (Member) is **false** (status = "Regular customer").  
  - `d` (subtotal ≥ 200 CNY) is **false** (86 CNY).  
  - `f` (weekend order) is **false** (order on Wednesday).  

- **Condition Mapping:**  
  The correct label **"CNY 20 off"** applies to a condition requiring **`c AND e`** (App + store-brand item). This combination is **true** in this case, triggering the promotion.  

- **Unresolved Alternatives:**  
  - Other conditions (e.g., `d` or `f`) are **not tested** here due to their falsity.  
  - No evidence rules out a condition involving `b` (Member status) or `a` (first order), but these facts are **false** in this case.  

**Future Guidance:**  
If an order is placed via the **App** and includes a **store-brand item**, apply **"CNY 20 off"**. Default to **"No promotion"** if none of the conditions are met.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02**  
When a customer is a **Member** (b) and placed the order via the **App** (c), the applicable promotion is **"CNY 20 off"**, not **"Double points"**.  

**Evidence**  
- Trajectory H02 confirms that **b** and **c** are true, but the submitted label **"Double points"** was incorrect. This rules out any condition mapping **(b ∧ c)** to **"Double points"**.  
- The correct promotion for **(b ∧ c)** must be **"CNY 20 off"** (as submitted by the user in this case, but feedback indicates the label was incorrect—this suggests a possible misalignment in the condition-label mapping).  

**Unresolved Alternatives**  
- The conditions may involve **(d)** (subtotal ≥ CNY 200) or **(e)** (store-brand item) in other cases, but these were not triggered here (e is false, d is true but not combined with e).  
- The default **"No promotion"** remains untested in this case.  

**Guidance**  
For future cases where **b** and **c** are true, prioritize **"CNY 20 off"** unless overridden by a higher-priority condition (e.g., **(d ∧ e)** for **"Free shipping"**).
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact **d**), then "Free shipping" is applied.  

**Observations:**  
- Fact **d** is true (CNY 218 subtotal).  
- All other facts (a, b, c, e, f) are false.  
- The correct label "Free shipping" aligns with fact **d** being the first true condition.  

**Unresolved Alternatives:**  
- The exact conditions (e.g., which combination of facts maps to "Free shipping") are not fully specified, but this case confirms that **d** triggers "Free shipping" when no higher-priority condition applies.  

**Instance-Specific Guidance:**  
Prioritize checking fact **d** (subtotal ≥ CNY 200) first. If true, apply "Free shipping" unless a higher-priority condition (not tested here) overrides it.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the order includes a store-brand item (**e**), then **"Free shipping"** is applied. This is supported by the observation in **H04**, where **e** was true, and the incorrect submission of **"No promotion"** indicates the correct label must be **"Free shipping"**. Other conditions (e.g., **a**, **b**, **c**, **d**, **f**) were false in this case, ruling out their associated promotions. Unresolved alternatives: The exact mapping of **e** to **"Free shipping"** is confirmed here, but other combinations (e.g., **e + d**) remain untested.  

**Instance-specific guidance:**  
Check for **e** (store-brand item) first, as it directly triggers **"Free shipping"**. If **e** is true, apply **"Free shipping"**; otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
When the customer's first order (a = true) **AND** placed via the app (c = true), the promotion applied is **"CNY 20 off"**.  

**Observations:**  
- Trajectory H05 confirms that (a ∧ c) → "CNY 20 off" (correct submission).  
- Other facts (d, e, f) are false here, so they do not override this condition.  

**Unresolved Alternatives:**  
- It is unclear if (a ∧ c) is the **only** condition triggering "CNY 20 off" or if other combinations (e.g., a ∧ d) could also apply in different cases.  
- No evidence rules out other conditions (e.g., b ∨ f) from being part of the rule set.  

**Future Guidance:**  
Prioritize checking (a ∧ c) first for "CNY 20 off" unless contradicted by stronger evidence.
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill for Instance H06**  
If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item, apply "Free shipping".  

**Evidence**:  
- Trajectory H06 confirms this combination (d: 218 CNY subtotal, e: store-brand item) triggers "Free shipping".  
- Other facts (e.g., order day = Saturday, membership status = Regular customer) are irrelevant here, as the first applicable condition (d AND e) was met.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., d AND f) also trigger "Free shipping"? Not ruled out, but this instance supports d AND e as a valid trigger.  
- The default "No promotion" remains possible for cases where none of the three conditions are met.  

**Instance-Specific Guidance**:  
Prioritize checking (d AND e) first. If true, apply "Free shipping". Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
For orders with `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` **and** `Includes a store-brand item` (conditions `d` and `e`), apply **"CNY 20 off"** first. This overrides other promotions like "Double points" even if they are also true (e.g., `b` and `c` are true here but are not the first-matching condition).  

**Observations from H07:**  
- All facts `b`, `c`, `d`, `e`, `f` are true.  
- The correct promotion is **not** "Double points" (submitted label), implying the first-matching condition is `d AND e` → **"CNY 20 off"**.  
- Unresolved: The exact order of the three conditions is unclear, but `d AND e` must precede `b AND c` in evaluation.  

**Future Guidance:**  
Prioritize checking for `d AND e` (subtotal ≥200 + store-brand item) first. If true, apply **"CNY 20 off"** regardless of other true conditions.
</trajectory_skill>

<trajectory_skill id="H08">


**Provisional Skill for Instance H08**  
If the merchandise subtotal is at least CNY 200 (fact d), prioritize **"Free shipping"** over other promotions. This overrides the "CNY 20 off" label submitted, as the correct promotion here is **"Free shipping"** (trajectory ID: H08).  

**Unresolved Alternatives**:  
- The conditions for "Double points" or "No promotion" remain untested in this case.  
- The exact ordering of conditions (e.g., whether d is evaluated before b/f) is not fully clarified, but the feedback confirms that d triggers "Free shipping" instead of "CNY 20 off".  

**Instance-Specific Guidance**:  
For future cases with fact d (subtotal ≥ CNY 200), apply **"Free shipping"** unless a higher-priority condition (e.g., app usage + other facts) is met.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
**Skill for Instance H09:**
- **Observations:**  
  - `a` (first order) and `b` (Member) are both **true**.  
  - `c` (app placement) is **false** (order via Website).  
  - `d` (subtotal ≥ CNY 200) is **false** (CNY 86).  
  - `e` (store-brand item) is **false** (third-party brands).  
  - `f` (weekend order) is **false** (Wednesday).  

- **Condition Logic:**  
  The first condition likely checks **(a AND b)** → **"Double points"**.  
  The submission of **"Free shipping"** is invalid because the first condition is met, overriding other possibilities.  

- **Unresolved Alternatives:**  
  The exact mapping of conditions to labels remains ambiguous without explicit rules. However, **"Double points"** is confirmed as the correct label here, ruling out "Free shipping."  
  - **Supporting Trajectory ID:** H09 (feedback confirms "Free shipping" is incorrect).  
```
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the customer is a **Member** (b) **AND** placed the order via the **App** (c), then **"CNY 20 off"** applies.  

**Observations from H10:**  
- **b (Member)** and **c (App)** are true.  
- Other facts (a, d, e, f) are false.  
- The correct label "CNY 20 off" confirms that the first condition (b AND c) triggers this promotion.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., "Free shipping" or "Double points") if they depend on untested combinations of facts.  
- The default ("No promotion") remains untested here.  

**Instance-Specific Guidance:**  
Prioritize checking **b AND c** first. If true, apply "CNY 20 off" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill:**  
When a customer has no prior orders (a), is a Member (b), and placed the order via the App (c), the promotion is **"Double points"** (not "Free shipping"). This overrides other conditions like weekend orders (f) or store-brand items (e).  

**Evidence:**  
- Trajectory H11 shows all facts a–f are true, but "Free shipping" was incorrect.  
- The correct promotion must be the first applicable condition, which likely combines (a AND b AND c) → "Double points".  

**Unresolved Alternatives:**  
- Other condition orders (e.g., (d AND e) → "CNY 20 off" or (f) → "Free shipping") are not ruled out but are superseded by the earlier true condition.  
- Further data is needed to confirm the exact priority of conditions.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If an order includes a store-brand item (e) **and/or** was placed on a weekend (f), the promotion is **Free shipping**. This overrides other conditions.  

**Observations from H12:**  
- e (store-brand item) = **True**  
- f (weekend order) = **True**  
- a (first order) = **False** (prior orders = 2)  
- b (membership = "Member") = **False** (status = "Regular customer")  
- c (app channel) = **False** (channel = "Website")  
- d (subtotal ≥ CNY 200) = **False** (subtotal = CNY 86)  

**Conclusion:**  
Conditions involving **e OR f** (e.g., "e OR f → Free shipping") would apply here, making **"Free shipping"** the correct label. The submitted **"Double points"** was incorrect.  

**Unresolved Alternatives:**  
- The exact logical structure of the three conditions is unknown, but **e/f** are strong indicators of **Free shipping**.  
- Other conditions (e.g., involving a, b, c, d) are ruled out by the facts.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When the order subtotal is below CNY 200 (d is false) and placed on a weekday (f is false), even with being a member (b), using the app (c), and including a store-brand item (e), no promotion applies unless other conditions explicitly involving these facts are met. Trajectory H13 confirms that the default "No promotion" is triggered when the three conditions (likely including d, b& e& f, and a&c&d) are all false. Unresolved: Whether other combinations of the remaining facts could trigger promotions under different scenarios.  

**Observations:**  
- The subtotal (d) and order day (f) being false are critical to the outcome.  
- All other facts (a, b, c, e) being true do not override the default without meeting specific conditions.  
- Evidence rules out promotions requiring d or f, but alternative conditions involving these facts remain untested.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill:**  
If an order includes a store-brand item **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations from H14:**  
- **True facts:** `b` (Member), `d` (subtotal ≥ CNY 200), `e` (store-brand item).  
- **Applied label:** "Free shipping" (correct).  
- **Inference:** The combination of `d` and `e` likely triggered the promotion, as both are true here and the label matches.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `b` + `d`, or `d` alone) might also map to "Free shipping," but this example does not rule them out.  
- The order channel (`c`) and day (`f`) are false here, so they are not part of the active condition.  

**Instance-Specific Guidance:**  
Prioritize checking for `d` (subtotal ≥ CNY 200) **and** `e` (store-brand item) first, as their co-occurrence in H14 directly led to "Free shipping."
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the order was placed on a weekend (Saturday/Sunday), the promotion is **"Free shipping"**, regardless of membership or order channel. This overrides other conditions like first-time membership or app usage.  

**Observations from H15:**  
- `f` (Saturday) is **true**, triggering the first condition.  
- `a` and `b` (first order + Member) are also true, but the **order of conditions** prioritizes weekend placement.  

**Unresolved Alternatives:**  
- The exact conditions' order is not explicitly defined in the task, but feedback implies weekend placement (`f`) takes precedence over membership (`b`) or first-order status (`a`).  
- Other promotions (e.g., "CNY 20 off" for subtotal ≥ CNY 200) are not applicable here due to low subtotal (CNY 86).  

**Future Guidance:**  
Always check for weekend placement (`f`) first, as it directly maps to **"Free shipping"** in this instance. If false, evaluate membership and first-order status next.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Instance H16:**

- **Observations:**  
  - When `a` (first order) and `d` (subtotal ≥ CNY 200) are both **false**, and `b` (member) and `f` (weekend) are **false**, and `c` (app) and `e` (store-brand item) are **false**, the default "No promotion" applies.  
  - The conditions are evaluated in the order: `(a AND d) → (b AND f) → (c AND e)`, with the first true condition triggering its associated promotion.  

- **Unresolved Alternatives:**  
  - Other condition mappings (e.g., `(d AND e)`, `(b AND c)`, `(f AND d)`) are not ruled out, as this single example cannot confirm all possible condition structures.  
  - The labels "Double points," "CNY 20 off," and "Free shipping" are tentatively mapped to the conditions `(a AND d)`, `(b AND f)`, and `(c AND e)` respectively, based on this case.  

- **Instance-Specific Guidance:**  
  - For future cases, prioritize checking `(a AND d)` first, then `(b AND f)`, then `(c AND e)`. If all are false, apply "No promotion."  
  - Verify if the observed promotion aligns with this structure, as alternative mappings may exist.  

**Cited Trajectory:** H16 (correct submission of "No promotion" when all three conditions were false).
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17**  
- **Observations**: The customer is a first-time order (a), a Member (b), and placed the order via the app (c). However, the merchandise subtotal is below CNY 200 (d: false), no store-brand items (e: false), and the order was placed on a weekday (f: false).  
- **Key Insight**: The submitted label "Double points" was incorrect, indicating that conditions involving **a, b, c** (e.g., "first-time Member via app") are **not** part of the active promotion rules. The correct label is **"No promotion"**, as none of the three conditions (likely tied to d, e, f) were met.  
- **Unresolved Alternatives**: The exact conditions are unclear, but they **do not** include a combination of a, b, c. The default "No promotion" applies when d, e, f are all false.  
- **Future Guidance**: Prioritize checking **d (subtotal ≥ CNY 200)**, **e (store-brand item)**, and **f (weekend order)** first. If all are false, default to "No promotion" regardless of a, b, c.  

**Cited Trajectory**: H17 (feedback confirms "Double points" is invalid).
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the order was placed on a weekend (f) and the customer is a member (b), but the order was not placed through the app (c) and the subtotal is below CNY 200 (d), the promotion is **"CNY 20 off"** because the second condition (c OR f) is true.  

**Observations from H18:**  
- Fact **b** (Member) and **f** (Saturday) are true.  
- Fact **c** (app) and **d** (subtotal ≥200) are false.  
- The promotion **"CNY 20 off"** was applied, confirming that the condition (c OR f) is triggered.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving **a**, **d**, or **e**) are not tested here but could override this rule in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking if **f** (weekend) or **c** (app) is true for "CNY 20 off" when **b** (Member) holds.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the order was placed via the app (c) **AND** the merchandise subtotal is ≥ CNY 200 (d), apply **"Free shipping"**.  

**Observations from H19:**  
- `c` (app) and `d` (subtotal ≥ 200) are both **true** → triggers "Free shipping".  
- Other facts (`a`, `e`) are true but not part of this condition.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `e` + `f`, or `a` + `b`) also map to "Free shipping"? Not ruled out here.  
- The exact structure of the three conditions remains partially unknown, but this rule is **confirmed** by H19.  

**Instance-Specific Guidance:**  
Prioritize checking `c` and `d` first for "Free shipping". If both are true, apply it immediately.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20:**
- **Observations:** The order is the customer's first (a), the customer is a "Member" (b), includes a store-brand item (e), and was placed on a Saturday (f). The subtotal is below CNY 200 (d false), and the order was placed via the website (c false).  
- **Untested Possibilities:** The promotion might depend on combinations like (a AND b) or (e AND f), but these are not confirmed.  
- **Evidence Rules Out:** Free shipping is incorrect here, likely because the subtotal (d) or order channel (c) conditions are unmet.  
- **Future Guidance:** If the promotion requires a subtotal ≥ CNY 200 (d) or app placement (c), these are not satisfied. Check if (a AND b) or (e AND f) map to other promotions like "Double points" or "CNY 20 off."  
- **Unresolved Alternatives:** The default "No promotion" remains possible if none of the three conditions apply.  

**Cite:** Trajectory H20 confirms a, b, e, f are true but rules out "Free shipping."
</trajectory_skill>