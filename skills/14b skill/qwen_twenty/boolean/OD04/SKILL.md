<trajectory_skill id="H01">


**Skill for Instance H01**  
If the customer is a first-time order (a), a Member (b), and placed the order via the app (c), then **"Double points"** applies. This overrides the default "No promotion" even if other conditions (e.g., subtotal < CNY 200 or non-weekend order) are false.  

**Observations:**  
- Trajectory H01 confirms **a, b, c** are true, triggering "Double points".  
- The submitted "No promotion" was incorrect because the first condition (a AND b AND c) is met.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully known, but this instance rules out any condition relying on **d** (subtotal ≥ CNY 200) or **f** (weekend).  
- Future cases must prioritize checking **a, b, c** first if they align with "Double points".
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill for Instance H02**  
If the customer’s first order (a) **and** merchandise subtotal ≥ CNY 200 (d), apply **"CNY 20 off"**.  

**Observations from Trajectory H02**:  
- **a** (prior orders = 0) and **d** (subtotal = 218 CNY) are true.  
- Other facts (**b**, **c**, **e**, **f**) are false.  
- The correct label "CNY 20 off" confirms that the first condition matches **a AND d**.  

**Unresolved Alternatives**:  
- No evidence rules out other condition combinations (e.g., **d AND e** or **f AND b**) for other labels, but these facts are false here.  
- The default label remains untested in this case.  

**Instance-Specific Guidance**:  
For future cases, prioritize **a AND d** → "CNY 20 off" when applicable.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
When the customer's first order (a), placed via app (c), and on a weekend (f), a promotion applies. The observed facts (a, c, f) rule out "No promotion" as the correct label. Since the subtotal (d) and store-brand item (e) are false, and membership (b) is "Regular customer," the promotion must be triggered by the combination of a, c, and f. This suggests a condition like **"a AND c AND f"** maps to **"Double points"** or **"Free shipping"**. However, the exact promotion (Double points vs. Free shipping) remains unresolved due to insufficient data.  

**Unresolved alternatives:**  
- Could "Free shipping" apply if the app channel (c) and weekend (f) override subtotal thresholds?  
- Could "Double points" apply as a first-time app user (a AND c) bonus, with weekend (f) being irrelevant?  

**Cited trajectory:** H03 (a, c, f true; "No promotion" is incorrect).
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04**  
- **Observations**:  
  - When **b (Membership: "Member")** and **d (Subtotal ≥ CNY 200)** are both true, the promotion is **"Double points"** (as in H04).  
  - Other facts (a, c, e, f) are not critical here but must be used in other conditions.  

- **Untested Possibilities**:  
  - Whether **"Double points"** applies only when **b AND d** are true, or if other combinations (e.g., **b AND e**) could also trigger it.  

- **Evidence Rules Out**:  
  - **"CNY 20 off"** or **"Free shipping"** as the correct label in this case, since **b AND d** is true and evaluated first.  

- **Instance-Specific Guidance**:  
  Prioritize **b AND d** for **"Double points"**. If false, test other conditions using remaining facts (e.g., **c OR f** for **"CNY 20 off"**).  

- **Unresolved Alternatives**:  
  - The exact structure of the second and third conditions (e.g., whether **c OR f** or **a AND e**) remains unconfirmed.  

**Example**:  
If **b (Member)** and **d (Subtotal ≥ 200)** are true, apply **"Double points"**. Otherwise, proceed to check other conditions.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the order includes a store-brand item (e) and the subtotal is ≥ CNY 200 (d), but the order was placed on a weekend (f), the promotion **does not** apply because the third condition (d AND e AND NOT f) fails. This overrides potential triggers from other conditions.  

**Observations from H05:**  
- e (store-brand item) and d (subtotal ≥ 200) are true, but f (weekend) is also true.  
- The third condition (d AND e AND NOT f) is explicitly false due to f being true.  
- Since all three conditions are false, the default "No promotion" is applied.  

**Unresolved Alternatives:**  
- No evidence confirms whether other combinations of conditions (e.g., c AND d) would trigger promotions in different contexts.  
- The exact mapping of the three conditions to labels remains ambiguous without additional examples.  

**Instance-Specific Guidance:**  
When f (weekend) is true, even if d and e are true, the third condition fails, leading to "No promotion" unless another condition (e.g., c AND b) is true.
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill:**  
If the customer's first order (`a` is true), the promotion is **"Double points"**, regardless of other factors. This is supported by observation **H06**, where `a` was true and the correct label was "Double points". Other conditions (e.g., `e` or `d`) are not evaluated if `a` is true.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions (e.g., whether `a` alone or in combination with other facts triggers "Double points") remains ambiguous.  
- It is unclear if `e` or other facts could override this rule in cases where `a` is false.  

**Instance-Specific Guidance:**  
Prioritize checking `a` (first order) first. If true, apply "Double points" immediately. Do not evaluate other conditions unless `a` is false.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
When the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item (conditions `d` and `e`), the promotion is **"CNY 20 off"**, overriding other potential promotions. This is supported by the observation where `d` and `e` were true, but the submitted label "Double points" was incorrect.  

**Instance-Specific Guidance:**  
- **Condition 1:** `d AND e` → "CNY 20 off" (applies here, as `d` and `e` are true).  
- **Unresolved Alternatives:** Other conditions (e.g., `a AND b` → "Double points") may be valid in different scenarios but are overridden by higher-priority conditions.  
- **Trajectory ID:** H07 confirms that `d` and `e` take precedence over `a` and `b` in this instance.  

**Next Steps:**  
Test if `d AND e` is the first condition in the rule set. If so, prioritize it over other combinations.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the customer is a **Member** (b) **and** the order includes a **store-brand item** (e), then **"Double points"** applies. This is supported by trajectory **H08**, where both facts were true, and the correct label was "Double points".  

**Unresolved Alternatives:**  
- Other combinations of facts (e.g., app usage + subtotal ≥ 200) may map to other promotions, but they are untested in this instance.  
- The default ("No promotion") remains unconfirmed unless all conditions fail.  

**Instance-Specific Guidance:**  
Prioritize checking for **b AND e** first. If true, apply "Double points". Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
**Skill for Instance H09:**

If the customer is a **Member** and the order was placed on a **Saturday or Sunday**, the promotion is **"Free shipping"**. This overrides other conditions, including the **CNY 20 off** promotion (which applies only if the subtotal ≥200 and no store-brand item is present). 

**Observations:**
- The order meets **b** (Member) and **f** (Saturday), triggering **Free shipping**.
- The submitted **"CNY 20 off"** is incorrect because the **third condition** (b AND f) takes precedence over the **second condition** (d AND NOT e).

**Unresolved Alternative:**  
If the **third condition** (b AND f) were not present, the **second condition** (d AND NOT e) would apply, yielding **CNY 20 off**. However, the feedback confirms that **Free shipping** is the correct label here.
```
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
When a customer is a **Member** (b) and placed the order via the **App** (c), this combination triggers a promotion (e.g., "Double points" or "CNY 20 off"). Even if other facts (e.g., store-brand item or weekend order) are true, the first applicable condition takes precedence. The default "No promotion" is only valid if **none** of the three conditions are met.  

**Observations from H10:**  
- **b (Member)** and **c (App)** are true → Likely triggers a promotion (e.g., "Double points").  
- **e (store-brand)** and **f (Saturday)** are also true, but the first condition (b AND c) would override.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") is unclear.  
- It’s possible that "Free shipping" or "CNY 20 off" applies if the conditions involve **e AND f** or **d (subtotal ≥ 200)**, but **d is false** here.  

**Guidance:**  
Prioritize checking **b AND c** first, as they are true in this case. Avoid defaulting to "No promotion" unless all three conditions are explicitly false.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
This observation confirms that the default "No promotion" is incorrect. The customer is a first-time order (a), a Member (b), and purchased a store-brand item (e). These facts suggest that a promotion condition combining **a AND b AND e** (e.g., "Double points") may apply. However, the order was placed via Website (c is false), subtotal < CNY 200 (d is false), and weekend (f is true) could also trigger other conditions. Since the correct promotion is unknown, future cases should prioritize testing combinations of **a, b, e** or **f** against the label options.  

**Unresolved alternatives:**  
- The promotion might be "Double points" (a, b, e) or "Free shipping" (f).  
- The conditions for "CNY 20 off" (e.g., d or f) are untested here.  
**Cited trajectory:** H11.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12**  
Observations confirm:  
- `e` (store-brand item) and `f` (weekend order) are **true**.  
- `d` (subtotal ≥ CNY 200) is **false** (only CNY 86).  

**Provisional Rule**:  
If an order includes a store-brand item **and** is placed on a weekend (`e AND f`), the promotion is **"Free shipping"**, not "CNY 20 off".  

**Unresolved Alternatives**:  
- No evidence confirms whether `e AND f` directly maps to "Free shipping" or if other conditions (e.g., `a AND b AND c`) might override it.  
- The default "No promotion" remains possible if none of the conditions are met, but `e AND f` is explicitly true here.  

**Instance-Specific Guidance**:  
For future cases with `e AND f`, prioritize "Free shipping" unless contradicted by a higher-priority condition (e.g., `d` being true). The submitted "CNY 20 off" is invalid here.  

**Supporting Trajectory ID**: H12.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
- **Observations**:  
  - The order qualifies for **a (first order)**, **d (subtotal ≥ CNY 200)**, and **e (store-brand item)**.  
  - The submitted label **"No promotion"** is incorrect, so at least one condition must apply.  
- **Untested Possibility**:  
  - The promotion conditions may involve **a AND d** (e.g., "CNY 20 off") or **e** (e.g., "Double points").  
- **Evidence Rules Out**:  
  - The default "No promotion" is invalid here because **a AND d** are both true, triggering a promotion.  
- **Instance-Specific Guidance**:  
  - Prioritize conditions using **a AND d** (first order + subtotal ≥ CNY 200) or **e** (store-brand item) for promotions.  
- **Unresolved Alternatives**:  
  - Cannot confirm whether **a AND d** maps to "CNY 20 off" or "Double points" without further data.  

**Trajectory ID**: H13
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill:**  
If the order includes a store-brand item **and** the merchandise subtotal is at least CNY 200 (facts **d** and **e**), apply **"Double points"**.  

**Observations from H14:**  
- **d** (subtotal ≥ CNY 200) and **e** (store-brand item) are both true.  
- **a**, **b**, **c**, and **f** are false.  
- The correct label was **"Double points"**, confirming this combination triggers that promotion.  

**Unresolved Alternatives:**  
- The exact mapping of other conditions (e.g., which single fact or combination maps to "CNY 20 off" or "Free shipping") remains unknown.  
- No evidence rules out that other conditions might involve **d** alone or **e** alone.  

**Instance-Specific Guidance:**  
Prioritize checking for **d AND e** first, as this combination directly maps to **"Double points"**. If false, evaluate remaining conditions using the shared structure.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15:**  
If the order was placed via the app **AND** the subtotal is ≥CNY200 (facts **c** and **d**), then "Free shipping" applies. This overrides the default "No promotion" because the conditions are met, even though the customer is not a member (**b** is false) and lacks store-brand items (**e** is false).  

**Unresolved Alternatives:**  
- The order also meets **a** (first order) and **f** (weekend), which might trigger "Double points" if those facts were prioritized in the conditions. However, the feedback confirms the correct label is not "No promotion," so at least one condition must be true.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **c** (app) and **d** (subtotal ≥200) first, as they are satisfied here. Avoid assuming "No promotion" when other conditions are met, even if membership (**b**) or store-brand items (**e**) are absent.  

**Supporting Trajectory ID:** H15 (feedback confirms "No promotion" is incorrect).
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
If the order is placed on a weekday (¬f) and does not meet any other promotion-specific conditions (e.g., weekend requirement, combined membership/app usage, or subtotal thresholds), the default "No promotion" applies. This observation rules out promotions requiring weekend placement (f) or other unmet combinations, even with true facts like membership (b), app usage (c), and store-brand items (e).  

**Unresolved Alternatives:**  
The exact conditions for the three promotions remain unspecified, but the weekday order day (f: false) likely excluded promotions tied to weekends. Other conditions (e.g., combined a+b, c+d, e+f) may have been untested or not triggered in this case.  

**Instance-Specific Guidance:**  
Prioritize checking for weekend (f) in promotions requiring it. If no other conditions are met, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
For this instance, the three conditions are likely:  
1. **a AND b** (First order and membership is "Member")  
2. **c AND e** (App order and includes store-brand item)  
3. **d AND f** (Subtotal ≥ CNY 200 and weekend order)  

**Observations from H17:**  
- **a** is true (prior orders = 0), but **b** is false (membership is "Regular customer"), so **Condition 1 is false**.  
- **c** is true (app order), but **e** is false (third-party brands), so **Condition 2 is false**.  
- **d** is true (subtotal = 218 CNY), but **f** is false (Wednesday), so **Condition 3 is false**.  

**Conclusion:**  
All three conditions are false, so the default **"No promotion"** applies. This suggests the conditions are structured as above. Unresolved alternatives include other combinations of facts, but this configuration aligns with the feedback.  

**Instance-specific guidance:**  
- If **a AND b** is true, apply the first promotion.  
- If **c AND e** is true, apply the second promotion.  
- If **d AND f** is true, apply the third promotion.  
- Otherwise, use **"No promotion"**.  

**Trajectory ID:** H17
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
- **Observations**:  
  - `a` (first order) is **true** (prior orders = 0).  
  - `b` (membership = "Member") is **false** (status = "Regular customer").  
  - `c` (placed via app) is **false** (channel = "Website").  
  - `d` (subtotal ≥ CNY 200) is **false** (subtotal = CNY 86).  
  - `e` (store-brand item) is **false** (brands = "Third-party only").  
  - `f` (weekend order) is **false** (day = "Wednesday").  

- **Condition Evaluation**:  
  - **Condition 1**: Likely requires `a AND c AND d` → **false** (fails on `c` and `d`).  
  - **Condition 2**: Likely requires `e OR f` → **false** (both `e` and `f` are false).  
  - **Condition 3**: Likely requires `b OR d` → **false** (both `b` and `d` are false).  
  - **Default**: "No promotion" applies.  

- **Conclusion**:  
  The submitted label "Free shipping" is invalid. None of the conditions are met, so the correct label is **"No promotion"**.  

- **Unresolved Alternatives**:  
  - The exact logic of the three conditions is unclear, but they must collectively use all six facts.  
  - Future cases should prioritize checking if any condition includes `a` (first order) with other facts like `c` or `d`.  

**Instance-Specific Guidance**:  
If an order is the customer’s first (`a`), has no store-brand items (`e`), and lacks sufficient subtotal (`d`), default to "No promotion" unless a condition explicitly includes `a` with other untested facts.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
If the customer is a **Member** (b) **AND** the merchandise subtotal is ≥ CNY 200 (d), apply **"Double points"**.  

**Observations from H19**:  
- **True facts**: b (Member), d (subtotal ≥ 200), e (store-brand item), f (weekend).  
- **Submitted label**: "Double points" (correct).  
- **Implication**: The first condition evaluated must have been **b AND d**, as these facts are true and map to "Double points". Other combinations (e.g., e AND f) are untested but possible in other cases.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., e AND f) also trigger "Double points" or a different promotion? Not confirmed here.  
- The exact ordering of conditions and their mappings remain partially unknown.  

**Instance-Specific Guidance**:  
Prioritize **b AND d** for "Double points" in future cases where both apply. Verify if other conditions (e.g., e/f) might override this in different scenarios.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20:**

- **Observations:** This order is the customer's first (a), placed via app (c), includes a store-brand item (e), and was placed on a weekend (f). Membership status is "Regular customer" (b is false), and subtotal is below CNY 200 (d is false).  
- **Supported Rule:** When **a (first order)**, **c (app)**, and **e (store-brand item)** are all true, the promotion "Free shipping" applies.  
- **Unresolved Alternatives:** Other combinations (e.g., involving f or d) are untested. For example, if the condition had required **f (weekend)** or **d (subtotal ≥ 200)**, this might not have triggered "Free shipping."  
- **Instance-Specific Guidance:** Prioritize conditions involving **a**, **c**, and **e** for "Free shipping" when all are true. Avoid assuming weekend (f) or membership (b) influence in this case.  

**Cited Trajectory ID:** H20 (correct submission: "Free shipping").
</trajectory_skill>