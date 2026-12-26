<trajectory_skill id="H01">


**Skill:**  
When the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"** as the first applicable condition.  

**Observations:**  
- The order meets **d** (subtotal ≥ CNY 200) and **e** (store-brand item), which likely triggers "Free shipping" before evaluating other conditions.  
- The submitted label "CNY 20 off" was incorrect because the promotion hierarchy prioritizes "Free shipping" over "CNY 20 off" in this case.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether "Free shipping" or "CNY 20 off" is evaluated first) remains ambiguous.  
- Other combinations of facts (e.g., **f** for "Double points") could also apply but were not tested here.  

**Instance-Specific Guidance:**  
Prioritize promotions based on the explicit order of conditions. If "Free shipping" is triggered by **d AND e**, it will override "CNY 20 off" even if **b, c, d** are also true.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02**  
If the customer’s first order (a), includes a store-brand item (e), and was placed on a weekend (f), apply **"CNY 20 off"**.  

**Observations**:  
- Trajectory H02 confirms this combination (a, e, f) maps to "CNY 20 off".  
- Other conditions (e.g., involving membership status or subtotal) are irrelevant here because they are false.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., a different combination of facts) triggering "CNY 20 off" in other cases.  
- The exact structure of the three conditions remains partially ambiguous, but this instance supports the above rule.  

**Future Guidance**:  
Prioritize checking for (a AND e AND f) first when evaluating promotions. If true, apply "CNY 20 off".
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03:**

- **Observations:**  
  The order satisfies **a (first order)** and **d (subtotal ≥ CNY 200)**. These two facts are sufficient to trigger the **first condition**, which maps to **"Double points"**.  

- **Untested Possibility:**  
  The exact grouping of facts into conditions (e.g., whether `a AND d` is the first condition) is inferred from the feedback. Alternative groupings (e.g., `a AND b` or `c AND d`) remain untested but are ruled out by the feedback.  

- **Evidence Rules Out:**  
  The label **"CNY 20 off"** is incorrect here because the first condition (triggered by `a` and `d`) takes precedence. The submission incorrectly assumed a lower-priority condition (e.g., `c AND d`) applied.  

- **Instance-Specific Guidance:**  
  Prioritize conditions that combine **a (first order)** and **d (subtotal ≥ CNY 200)** for **"Double points"**. Avoid assuming `c (app order)` or `e (store-brand item)` as primary triggers unless higher-priority conditions are false.  

- **Unresolved Alternatives:**  
  The exact structure of the three conditions is not fully confirmed, but the feedback confirms that `a` and `d` together override other potential combinations.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the customer is a *Member* (b) **and** the merchandise subtotal is at least CNY 200 (d), apply **"Double points"**.  

**Observations from H04:**  
- **b (Member)** and **d (subtotal ≥ 200 CNY)** are both true.  
- These facts align with the correct label **"Double points"**, suggesting this pair triggers the first condition.  
- Other facts (**e**, **f**) are also true but may belong to subsequent conditions or defaults.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unclear (e.g., whether **b AND d** is the first condition, or if **b AND e** or **d AND f** might also apply).  
- No evidence rules out other combinations (e.g., **b AND f** or **d AND e**) as potential triggers for "Double points" in other cases.  

**Instance-Specific Guidance:**  
Prioritize checking **b (Membership)** and **d (subtotal ≥ 200 CNY)** first for "Double points". If both are true, apply it immediately.
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for Instance H05**  
If the merchandise subtotal is at least CNY 200 (fact **d**), the promotion applied is **"CNY 20 off"**.  

**Observations:**  
- Fact **d** is true (218 CNY subtotal), and the submitted label "CNY 20 off" was confirmed correct.  
- Other facts (**a, b, c, e, f**) are false, ruling out their inclusion in conditions that would conflict with this conclusion.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions (e.g., whether **d** is the first condition) is not explicitly confirmed, but this instance supports **d → "CNY 20 off"** as a valid rule.  
- Other conditions involving combinations of facts (e.g., **b AND c**) are not tested here but remain possible in other cases.  

**Instance-Specific Guidance:**  
Prioritize checking **d** first when evaluating promotions, as it directly maps to "CNY 20 off" in this case.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06:**

- **Observations:**  
  - `a` is false (prior orders = 2).  
  - `b` is false (membership = "Regular customer").  
  - `c` is false (order channel = "Website").  
  - `d` is false (subtotal = CNY 86 < 200).  
  - `e` is false (brands = "Third-party only").  
  - `f` is false (order day = Wednesday).  

- **Conclusion:** All six facts are false. No condition can be satisfied, so the **default** ("No promotion") applies.  

- **Unresolved Alternatives:**  
  - The exact conditions for "Free shipping" are not explicitly stated in the task definition, but the submission of "Free shipping" was incorrect. Future cases must prioritize verifying fact validity before assuming promotion eligibility.  

- **Guidance:** Always evaluate the three conditions in order, using only the facts that are explicitly true. If none apply, default to "No promotion." Avoid assumptions about untested promotion rules.  

**Trajectory ID:** H06
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are **true**.  
  - `d` (subtotal ≥ 200 CNY) is **false** (only 86 CNY).  
  - `e` (store-brand item) and `f` (weekend) are **true**, but `c` (app order) is **false**.  

- **Condition Mapping**:  
  - **Condition 1**: `a AND b` → "Double points" (applies here, as both are true).  
  - **Condition 2**: `d AND e` → "CNY 20 off" (fails due to `d` being false).  
  - **Condition 3**: `f AND c` → "Free shipping" (fails due to `c` being false).  

- **Conclusion**:  
  The correct promotion is **"Double points"**, as Condition 1 is satisfied. The submitted "CNY 20 off" is invalid because `d` is false.  

- **Unresolved Alternatives**:  
  - No evidence rules out other condition mappings (e.g., `a OR b` instead of `a AND b`).  
  - Default "No promotion" is not triggered, as Condition 1 applies.  

**Future Guidance**: Prioritize `a AND b` for "Double points" when both are true, regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the customer is a "Member" **AND** the order includes a store-brand item, apply **"Double points"**.  

**Observations from H08:**  
- **b (Member)** and **e (store-brand item)** are both true, triggering "Double points" as the first valid condition.  
- Other facts (a, c, d) are false, and **f (Saturday)** is unused in this case.  
- The default ("No promotion") is not applied because the first condition is satisfied.  

**Unresolved Alternatives:**  
- The role of **f (weekend order)** and **d (subtotal ≥ 200)** in other conditions remains untested here.  
- The exact grouping of facts into conditions is inferred but not explicitly confirmed by this case alone.  

**Instance-Specific Guidance:**  
Prioritize checking for **b AND e** first. If true, apply "Double points" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill Induction for Instance H09**  
- **Observations**:  
  - The order is the customer's first (a), they are a "Member" (b), placed via app (c), includes a store-brand item (e), and was placed on Saturday (f).  
  - Merchandise subtotal is **< CNY 200** (d is false).  
- **Confirmed Conditions**:  
  - At least one of the three conditions must be true (since "No promotion" is incorrect).  
  - The **most likely true condition** is **a AND b** (first order + member), which would trigger **"Double points"**.  
  - Alternatively, **e AND f** (store-brand + weekend) could trigger **"Free shipping"**.  
- **Unresolved Ambiguity**:  
  - The exact condition structure is unknown, but the presence of **a, b, e, f** rules out "CNY 20 off" (requires d).  
  - The correct promotion is either **"Double points"** or **"Free shipping"**, depending on the priority of conditions.  
- **Instance-Specific Guidance**:  
  - If the first condition checks **a AND b**, label **"Double points"**.  
  - If the first condition checks **e AND f**, label **"Free shipping"**.  
  - Avoid defaulting to "No promotion" when **a, b, e, f** are all true.  

**Provisional Skill**:  
> If the order is a first-time member's (a) and they are a "Member" (b), apply **"Double points"**. If the order includes a store-brand item (e) and was placed on Saturday/Sunday (f), apply **"Free shipping"**. Do not default to "No promotion" when these facts are present.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
If the customer is a first-time order (a) **AND** is a member (b), then "Double points" is applied.  

**Observations:**  
- In **H10**, `prior_completed_orders = 0` (a = true) and `membership_status = "Member"` (b = true). These facts triggered "Double points" as the correct promotion.  
- Other facts (c, d, e) are also true here, but the first condition (a + b) was evaluated first and determined the promotion.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., involving c, d, or e) could also map to "Double points" or other promotions. This example only confirms the priority of a + b.  
- The exact structure of the three conditions is not fully determined, as only one condition (a + b) was tested here.  

**Instance-Specific Guidance:**  
For future cases where a = true and b = true, prioritize "Double points" unless contradicted by feedback.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When the customer's first order (a), placed via app (c), and merchandise subtotal ≥ CNY 200 (d), the applicable promotion is **"CNY 20 off"**, not "Free shipping". This overrides the weekend (f) and app channel (c) combination that might otherwise trigger "Free shipping".  

**Unresolved Alternative:**  
The exact condition for "Free shipping" remains ambiguous, as it could require a store-brand item (e) or membership (b), both of which are false here.  

**Instance-Specific Guidance:**  
Check if "CNY 20 off" applies to first-time app users with subtotal ≥ CNY 200. Rule out "Free shipping" unless store-brand items (e) or membership (b) are present.  

**Supporting Trajectory ID:** H11 (incorrect submission of "Free shipping" confirmed).
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Instance H12**  
If the order was placed via the app **AND** the merchandise subtotal is at least CNY 200, then **Free shipping** applies.  

**Observations from H12:**  
- **c** (App) and **d** (Subtotal ≥ CNY 200) are both true.  
- The first evaluated condition matching these facts triggered "Free shipping" (confirmed correct).  

**Unresolved Alternatives:**  
- Other condition combinations (e.g., involving **f** or **e**) are untested but could also map to promotions.  
- No evidence rules out other conditions using **a**, **b**, or **e** in different groupings.  

**Instance-Specific Guidance:**  
Prioritize conditions combining **c** and **d** for "Free shipping." Avoid assuming exclusivity of this rule; alternative mappings remain possible.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
- **Observations**:  
  - `c` (App order) and `d` (subtotal ≥ CNY 200) are **true**.  
  - `b` (Membership = "Member") is **false** (customer is "Regular customer").  
  - `f` (Weekend order) is **false** (order on Wednesday).  
  - `e` (Store-brand item) is **true** but unused in this case.  

- **Provisional Rule**:  
  If **`c` AND `d`** are true, apply **"CNY 20 off"**.  

- **Untested Possibilities**:  
  - Whether `e` (store-brand item) interacts with other conditions (e.g., `f` for free shipping).  
  - Whether `b` (membership status) affects promotions if the customer were a "Member" instead of "Regular customer".  

- **Evidence Rules Out**:  
  - The default "No promotion" (since Condition 1 applies).  
  - "Double points" (requires `b` = "Member", which is false).  
  - "Free shipping" (requires `e` AND `f`, but `f` is false).  

**Guidance for Future Cases**:  
Prioritize checking **`c` AND `d`** for "CNY 20 off". If false, evaluate other conditions (e.g., `e` AND `f` for free shipping, or `b` for double points). Default to "No promotion" only if all three conditions are false.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
For orders placed on weekends (f) by members (b) via the app (c), the promotion is **"Double points"**. This is supported by trajectory H14, where the submitted "No promotion" was incorrect, and the conditions b (Member), c (App), and f (Saturday) are all true. The evidence rules out "No promotion" and aligns with **Double points** as the correct label. Unresolved: Whether other conditions (e.g., subtotal or brand) could override this, but they are false here.  

**Instance-specific guidance:**  
- If the first condition checks **(b AND c)**, it triggers **Double points**.  
- If the third condition checks **f**, it might trigger **Free shipping**, but **Double points** is more likely given the membership and app usage.  
- **CNY 20 off** and **No promotion** are ruled out due to insufficient criteria (d and e are false).
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
When the order is placed on a weekend (f = true) and the customer is a member (b = true), but the order was not placed via the app (c = false) and the subtotal is below CNY 200 (d = false), the promotion is **not "Double points"**. This observation rules out the possibility that condition 1 (e.g., b + a) or condition 2 (e.g., c + d) applies here. Instead, the true condition likely involves f (weekend) or e (store-brand item), but since e is false, the promotion must map to the condition that includes **f**. The correct label is likely **"Free shipping"** or **"CNY 20 off"**, but further data is needed to distinguish between them.  

**Supporting Trajectory ID:** H15.  
**Unresolved Alternative:** The exact mapping of conditions to labels (e.g., whether f triggers "Free shipping" or "CNY 20 off") remains ambiguous without additional examples.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the customer's first order (a = true), the promotion is **"CNY 20 off"**. This is supported by trajectory **H16**, where the first-order condition (a) was true, and the submitted label "CNY 20 off" was confirmed correct.  

**Unresolved Alternatives:**  
- The role of **f (Saturday)** is untested here, as the first condition (a) was already true.  
- Other conditions (e.g., involving **d** or **e**) are not ruled out but were not triggered in this case.  

**Instance-Specific Guidance:**  
Prioritize checking **a** (first order) first, as it directly maps to "CNY 20 off" in this instance. If **a** is false, evaluate other conditions involving **f** or **d**.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17**  
When the customer is a **Member** (`b`) **AND** the merchandise subtotal is **≥ CNY 200** (`d`), apply **"CNY 20 off"**.  

- **Supporting Trajectory ID**: H17  
- **Observations**:  
  - `b` (Member) and `d` (subtotal ≥ 200) are both true.  
  - Other facts (`a`, `c`, `e`, `f`) are false and do not conflict with this rule.  
- **Unresolved Alternatives**:  
  - The exact combination of facts in the three conditions is unknown, but this rule is consistent with the correct feedback.  
  - Other conditions (e.g., involving `c`, `e`, or `f`) remain untested in this case.  

**Guidance**: Prioritize checking `b` and `d` first for "CNY 20 off" in future cases.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
### Provisional Skill for Instance H18

**Observations:**
- The order includes a store-brand item (e = true) and was placed on Saturday (f = true).
- The submitted label "CNY 20 off" was incorrect, indicating a higher-priority condition was met.

**Condition Inference:**
- The combination of **e AND f** (store-brand item + weekend order) likely maps to **"Free shipping"**.
- This condition takes precedence over **d** (subtotal ≥ CNY 200), which was previously assumed to trigger "CNY 20 off".

**Unresolved Alternatives:**
- Alternative mappings for **d** (e.g., "Double points") remain untested.
- The role of **c** (order channel) and **b** (membership status) in other conditions is unclear.

**Instance-Specific Guidance:**
- Prioritize **e AND f** for "Free shipping" when both are true.
- Avoid assuming **d** alone triggers "CNY 20 off" if a higher-priority condition exists.
```
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
- **Observations**:  
  - `b` (Membership: "Member") is **true**.  
  - `d` (Subtotal ≥ CNY 200) is **false** (86 < 200).  
  - `e` (Includes store-brand item) is **true**.  
  - `c` (App order) is **false** (Website).  
  - `a` (First order) is **false** (prior orders = 2).  
  - `f` (Weekend) is **false** (Wednesday).  

- **Condition Analysis**:  
  - The submitted label "CNY 20 off" likely relied on `b` (Member) alone, but the promotion likely requires **both `b` AND `d`** (Member + subtotal ≥ 200). Since `d` is false, this condition fails.  
  - Other conditions (e.g., `e AND c` for free shipping or `a OR f` for double points) also fail due to `c`, `a`, and `f` being false.  

- **Conclusion**:  
  No valid condition is met. The correct label is **"No promotion"**, not "CNY 20 off". The error arose from assuming `b` alone triggers the promotion, ignoring the subtotal requirement.  

- **Unresolved Alternatives**:  
  The exact conditions for "CNY 20 off" and "Free shipping" remain ambiguous, but the evidence rules out promotions requiring `d`, `c`, or `a`.  

**Guidance**: Always verify if additional facts (e.g., subtotal, channel) are required for promotions, even if one condition (e.g., membership) is met.
</trajectory_skill>

<trajectory_skill id="H20">


**Provisional Skill for Instance H20**  
If the customer's first order (a) **AND** is a member (b), apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H20 confirms that when `a = true` (prior orders = 0) and `b = true` (membership = "Member"), the promotion applied is **"CNY 20 off"**.  
- Other facts (c, d, e, f) are false in this case, so they do not override the first condition.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unknown. For example, the first condition might be `(a AND b)`, but it could also involve other combinations (e.g., `(a OR b)` or `(b AND c)`). This example only confirms that `(a AND b)` is **not ruled out** as a valid trigger for "CNY 20 off".  
- No evidence yet rules out other conditions (e.g., `(d AND e)` or `(f AND c)`) from applying in different scenarios.  

**Instance-Specific Guidance:**  
- Prioritize checking if `a` (first order) and `b` (member) are both true; if so, "CNY 20 off" is likely applicable.  
- If conflicting conditions arise in future cases, prioritize the earliest true condition in the ordered list.
</trajectory_skill>