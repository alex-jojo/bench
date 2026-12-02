<trajectory_skill id="H01">


**Skill:**  
If a customer has **no prior orders (a)**, is a **regular customer (b=False)**, placed the order via **app (c)**, has a **subtotal ≥ CNY 200 (d)**, includes a **store-brand item (e)**, and ordered on a **weekday (f=False)**, then the **default promotion "No promotion"** applies.  

This observation rules out any promotion conditions that depend on **b (membership status)** or **f (weekend order)**, as both are false here. However, the three specific conditions (and their labels) remain untested, as the default was triggered. Future cases with these facts should default to "No promotion" unless additional conditions are confirmed.  

**Unresolved:** The exact three conditions and their corresponding promotions are unknown. This example only confirms the default applies when a, c, d, e are true and b, f are false.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the order includes a store-brand item **and** was placed on a weekend (Saturday/Sunday), apply **Free shipping**. This is supported by trajectory H02, where `e` (store-brand item) and `f` (Saturday) were true, but "Double points" was incorrectly selected. The correct promotion for this combination is **Free shipping**.  

**Unresolved alternatives:**  
- Other conditions (e.g., `a` and `d` for "Double points" or `b` and `c` for "CNY 20 off") are untested in this case.  
- The exact mapping of conditions to labels remains partially unknown, but the evidence rules out "Double points" for this scenario.  

**Future guidance:**  
Prioritize checking for `e` (store-brand item) and `f` (weekend) first, as their combination triggers **Free shipping**. If these are false, evaluate other condition pairs (e.g., `a` with `d`, or `b` with `c`) based on available facts.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the order includes a store-brand item **and** the merchandise subtotal is at least CNY 200, apply **CNY 20 off** (confirmed by trajectory H03). This combination of facts (e AND d) triggers the promotion, regardless of other factors like membership status or order day.  

**Unresolved Alternatives:**  
- Could the promotion also be triggered by other conditions (e.g., membership + subtotal ≥ CNY 200)? Not ruled out here.  
- The role of order day (Saturday) or channel (Website) in other conditions remains untested.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **e (store-brand item)** and **d (subtotal ≥ CNY 200)** first, as their conjunction directly maps to the confirmed "CNY 20 off" promotion in this case.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
When the customer has **zero prior orders** (`a`), placed the order via **App** (`c`), and includes a **store-brand item** (`e`), the promotion is **not** "CNY 20 off". The correct label in this case was **not** "CNY 20 off" (as per feedback), ruling out any condition mapping `a AND c AND e` to "CNY 20 off".  

**Unresolved Alternatives**:  
- The promotion could be "Double points" (if `a AND c AND e` triggers that rule).  
- Or "Free shipping" (if another condition using these facts applies).  
- Or "No promotion" (if none of the conditions apply, but this is unlikely given `a`, `c`, and `e` are true).  

**Supporting Trajectory ID**: H04 (submission "CNY 20 off" was incorrect).  

**Guidance for Future Cases**:  
If `a`, `c`, and `e` are all true, avoid selecting "CNY 20 off" as the promotion. Test whether "Double points" or "Free shipping" aligns with the conditions.
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for Instance H05**  
When a customer has **no prior orders (a)**, is a **Member (b)**, and placed the order via the **App (c)**, but the **subtotal is < CNY 200 (¬d)** and the order **does not include a store-brand item (¬e)**, the promotion is **not "Double points"**.  

**Observations:**  
- Trajectory H05 confirms that conditions **a, b, c, and f** are true, but **d and e** are false.  
- The submitted label **"Double points"** was ruled out, indicating that the promotion logic does **not** trigger "Double points" under this combination of facts.  

**Unresolved Alternatives:**  
- The correct promotion could be **"No promotion"**, **"CNY 20 off"**, or **"Free shipping"**, but insufficient data distinguishes among them.  
- The exact conditions mapping to these labels remain unclear without further feedback.  

**Guidance:**  
Avoid labeling "Double points" when **a, b, c, and f** are true but **d and e** are false. Prioritize evaluating other conditions (e.g., subtotal thresholds or store-brand inclusion) if available.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
The customer's order does not meet any of the three conditions, leading to the default "No promotion." The true facts (b: Member, c: App, d: subtotal ≥200) are not sufficient to satisfy the conditions, likely due to the conditions requiring additional or conflicting facts (e.g., a: first order, e: store-brand item, f: weekend). The presence of false facts (a, e, f) and the structure of the conditions rule out promotions.  

**Unresolved Alternatives:**  
- The three conditions may involve combinations like "a AND b," "c AND e," or "d AND f," which are all false in this case.  
- Other conditions could involve "b OR c" (true) but might be overridden by later conditions. However, the feedback confirms "No promotion," implying all three conditions are false.  

**Instance-Specific Guidance:**  
Check if the conditions require combinations of facts that are not met (e.g., needing a store-brand item or a weekend order). Prior orders (a: false) and third-party brands (e: false) likely prevent triggering promotions.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill Induction:**  
In this case, the order meets multiple facts (b, c, d, e, f), but the correct label is "No promotion." This implies that none of the three conditions were met. The most plausible explanation is that the three conditions are structured to require **specific combinations** of facts that are not all satisfied here. For example, if one condition required **a AND b** (which is false), another required **c AND d** (true), and a third required **e AND f** (true), the first true condition would be the second, triggering a promotion. However, the feedback confirms "No promotion," ruling out this structure.  

**Alternative Explanation:**  
The three conditions might involve **negative constraints** (e.g., "if NOT a") or **exclusive groupings** of facts. For instance:  
- Condition 1: a (false)  
- Condition 2: (b AND c) AND NOT d (false, since d is true)  
- Condition 3: (e AND f) AND NOT c (false, since c is true)  

This would leave the default ("No promotion") as the only valid option. However, this is speculative, as the exact conditions are not revealed.  

**Instance-Specific Guidance:**  
- **Unconfirmed:** The exact conditions are unknown, but the presence of multiple true facts combined with the default label suggests that the conditions may require **specific, unmet combinations** (e.g., "only if a is true" or "only if d is false").  
- **Unresolved Alternatives:** The conditions could involve **interactions between facts** (e.g., "if b and c, but not e") that are not explicitly testable with this single observation.  

**Conclusion:**  
The correct label ("No promotion") indicates that the three conditions did not apply, even though multiple facts are true. This suggests the conditions are structured with **exclusive or conditional dependencies** not fully captured by this data point.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
- **Observations**:  
  - The three conditions likely are:  
    1. `b AND d` (Membership + subtotal ≥ CNY 200)  
    2. `c OR e` (App order or store-brand item)  
    3. `f AND a` (Weekend + first order)  
  - All three conditions were false in this case:  
    - `b` (Member) is true, but `d` (subtotal ≥ 200) is false → Condition 1 fails.  
    - `c` (App) and `e` (store-brand) are both false → Condition 2 fails.  
    - `f` (Saturday) is true, but `a` (first order) is false → Condition 3 fails.  
  - Default "No promotion" applies.  

- **Unresolved Alternatives**:  
  - Other condition groupings (e.g., `b OR f`, `d AND e`, `c OR a`) are not ruled out by this data.  
  - Cannot confirm if promotions like "Double points" or "CNY 20 off" are tied to untested combinations.  

- **Instance-Specific Guidance**:  
  - If a customer is a Member but does **not** meet the CNY 200 subtotal, and has no app orders or store-brand items, and is not a first-order customer, the default "No promotion" applies.  
  - Test conditions involving `b` (Membership) with other facts (e.g., `b AND f`) in future cases to refine rules.  

**Supporting Trajectory ID**: H08
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
When `a` (first order) is true, `b` (membership status is "Member") is false, `c` (app order) is true, `d` (subtotal ≥ CNY 200) is false, `e` (store-brand item) is true, and `f` (weekend order) is true, the default "No promotion" applies. This observation supports that the promotion logic does not trigger for non-members with low subtotals, even if they meet other criteria like app usage, store-brand items, or weekend orders.  

**Unresolved Alternatives:**  
The exact conditions for the three ordered rules are unknown. For example, it’s unclear if a combination of `e` and `f` (store-brand item + weekend) could trigger a promotion in other cases. This instance only confirms that the default applies here, not whether other conditions might override it in different scenarios.  

**Instance-Specific Guidance:**  
Check for non-member status (`b` false), low subtotal (`d` false), and app channel (`c` true) as factors contributing to "No promotion." Avoid assuming that store-brand items (`e`) or weekend orders (`f`) alone are sufficient for promotions.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill Induction for Instance H10**

**Observations from Trajectory H10:**
- The customer is a **Member** (fact **b** is true), has a **store-brand item** (fact **e** is true), and ordered on a **Saturday** (fact **f** is true). However, the **merchandise subtotal** is **CNY 86** (fact **d** is false), the order was placed via **Website** (fact **c** is false), and the customer has **2 prior completed orders** (fact **a** is false). The submitted label **"No promotion"** was confirmed correct.

**Provisional Skill:**
- **Default applies when:**
  - The **merchandise subtotal is < CNY 200** (fact **d** is false), **even if** the customer is a **Member** (fact **b**), has a **store-brand item** (fact **e**), and orders on a **weekend** (fact **f**).  
  - **Untested possibilities** include whether combinations of **b, e, and f** might trigger a promotion if **d** were true.  
  - **Evidence rules out** promotions requiring **d** (e.g., CNY 200 subtotal thresholds) or **a** (first-order exclusivity) in this case.

**Instance-Specific Guidance:**
- **Prioritize checking** the **merchandise subtotal** (fact **d**) first, as its falsity here **overrides** other true facts (b, e, f).  
- **Unresolved alternatives:** The exact conditions for promotions involving **b, e, and f** remain untested in this instance.  

**Example Skill Statement:**
> If the merchandise subtotal is below CNY 200 (d is false), the default "No promotion" applies **even if** the customer is a Member (b), includes a store-brand item (e), and orders on a weekend (f). This case confirms that **d** is a critical gatekeeper for promotions.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item (conditions **d** and **e**), the promotion is **"CNY 20 off"**. This overrides the incorrect submission of "Double points" (which would have required a different condition, such as **a AND b AND c**, but **c** is false here).  

**Observations:**  
- **d** (subtotal ≥ CNY 200) and **e** (store-brand item) are both true.  
- **a** (first order) and **b** (Member) are also true but do not trigger the promotion in this case.  
- **c** (app order) and **f** (weekend) are false.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which combination maps to "CNY 20 off") is inferred from the feedback.  
- Other conditions (e.g., **a AND b** or **d AND e AND f**) remain untested but are ruled out by the input data.  

**Instance-Specific Guidance:**  
For orders with **d** and **e** true, prioritize **"CNY 20 off"**. Avoid assuming "Double points" applies unless **a**, **b**, and **c** are all true.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Instance H12**  
If the customer is a **first-time order** (`a = true`) **and** a **Member** (`b = true`), the promotion is **"Double points"**, not "No promotion."  

**Observations:**  
- The order is the customer's first (`prior_completed_orders = 0`) and they are a Member (`membership_status = "Member"`).  
- The submitted label "No promotion" was incorrect, confirming that **a combination of a and b** triggers a promotion.  

**Unresolved Alternatives:**  
- The exact condition structure (e.g., `a AND b` vs. `a OR b`) is not fully confirmed, but the feedback rules out "No promotion" when both a and b are true.  
- Other conditions (e.g., involving `c`, `d`, or `e`) are not triggered here.  

**Future Guidance:**  
Prioritize checking if **a AND b** are true first, as this combination overrides the default "No promotion" in this instance.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When evaluating promotions, prioritize the first condition that matches the order facts. In this case, the order qualifies for **"CNY 20 off"** because it meets **a (first order)** and **d (subtotal ≥ CNY 200)**, which likely triggers the first condition. The submitted **"Free shipping"** was incorrect because the first applicable condition (CNY 20 off) overrides subsequent ones.  

**Observations from H13:**  
- **a (true)**, **c (true)**, **d (true)**, **b (false)**, **e (false)**, **f (false)**.  
- The order’s **first condition** (likely involving **a AND d**) is satisfied, making **"CNY 20 off"** the correct promotion.  
- **"Free shipping"** was incorrectly selected, ruling out any condition relying on **c AND d** as the first applicable rule.  

**Unresolved alternatives:**  
- The exact structure of the three conditions is unclear, but **a AND d** likely precedes **c AND d** in evaluation order.  
- The default ("No promotion") is not triggered here, as the first condition applies.  

**Future guidance:**  
Check for **a AND d** first. If true, apply **"CNY 20 off"**. Only proceed to subsequent conditions if the first is false.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill for Instance H14**  
- **Observed Facts**: `a` (first order), `c` (app), `d` (subtotal ≥200), `e` (store-brand item), `f` (weekend).  
- **Conditions Evaluated**:  
  - **Condition 1**: `a AND c AND d` → Likely triggers **"Double points"** (since all three are true).  
  - **Condition 2**: `e AND f` → Could trigger **"Free shipping"** (both true).  
  - **Condition 3**: `b` (membership is "Member") → False (membership is "Regular customer").  
- **Default**: **"No promotion"**.  
- **Correct Label**: **"Double points"** (Condition 1 applies first).  
- **Why "CNY 20 off" is incorrect**: The submitted label likely assumed Condition 2 or 3, but Condition 1 takes precedence.  
- **Unresolved**: The exact mapping of conditions to labels is not fully confirmed, but `a AND c AND d` strongly supports "Double points."  

**Instance-Specific Guidance**: Prioritize `a`, `c`, and `d` for "Double points." Avoid assuming "CNY 20 off" without verifying membership status (`b`).
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15:**

- **Observations:**  
  - The customer is a **first-time order** (`a = true`) and has a **merchandise subtotal ≥ CNY 200** (`d = true`).  
  - The order was placed on **Saturday** (`f = true`), but **not via the app** (`c = false`), and includes **no store-brand items** (`e = false`).  

- **Condition Evaluation:**  
  - If the first condition is **`a AND d`** → **"Double points"** applies.  
  - The submitted answer **"No promotion"** is incorrect because this condition is met.  

- **Unresolved Alternatives:**  
  - The **order channel** (`c`) and **product brands** (`e`) are false, ruling out promotions tied to them.  
  - The **weekend** (`f`) and **subtotal** (`d`) could trigger another condition (e.g., **"Free shipping"**), but the **priority** of conditions (as per task structure) would determine which applies first.  

- **Instance-Specific Guidance:**  
  Prioritize checking **`a AND d`** for **"Double points"** in first-time, high-subtotal orders. If this condition is true, it overrides other possibilities.  

**Cite:** Trajectory H15 confirms that `a` and `d` are sufficient to trigger a promotion, invalidating "No promotion" as a label.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16**  
If the customer's first order (a), is a member (b), and has a merchandise subtotal of at least CNY 200 (d), then apply **"CNY 20 off"**.  

**Evidence**:  
- Trajectory H16 confirms this rule: all three facts (a, b, d) are true, and the correct promotion is "CNY 20 off".  
- Other facts (c, e, f) are unused in this condition, as the first condition is satisfied.  

**Unresolved Alternatives**:  
- The other two conditions (using remaining facts) are not tested here, so their exact mappings to promotions remain unknown.  
- No evidence rules out the possibility of overlapping conditions or different orderings.  

**Future Guidance**:  
Prioritize checking for **(a AND b AND d)** first. If true, apply "CNY 20 off". Otherwise, evaluate subsequent conditions using the remaining facts (c, e, f).
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When the customer is a *Member* and placed the order via the *App* (facts **b** and **c** are true), but the merchandise subtotal is below CNY 200 (**d** is false) and no store-brand items are included (**e** is false), the promotion defaults to **"No promotion"**. This overrides the incorrect assumption that **"Double points"** applies here.  

**Observations:**  
- **b** (Member) and **c** (App) are true, but no other facts are met.  
- The submitted **"Double points"** was incorrect, ruling out any condition that would map **b** and **c** to that label.  
- The default **"No promotion"** is triggered because none of the three conditions are satisfied (all require additional facts not present here).  

**Unresolved Alternatives:**  
- The exact conditions for **"Double points"** remain unclear, as this case does not confirm or refute its triggers.  
- Other conditions (e.g., involving **a**, **d**, or **f**) are not active here.  

**Instance-Specific Guidance:**  
If **b** and **c** are true but **d** and **e** are false, always default to **"No promotion"** unless a condition explicitly links **b** and **c** to another label.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the order has prior completed orders (¬a), the merchandise subtotal is below CNY 200 (¬d), and the order was not placed on a weekend (¬f), then **"No promotion"** is the default. However, if the customer is a **Member** (b) and placed the order via the **App** (c), these facts may be part of other conditions in different scenarios.  

**Unresolved Alternatives:**  
The exact conditions for promotions are not fully determined here. While this case rules out promotions tied to (a AND b), (c AND d), or (e AND f), other combinations of facts (e.g., (b AND e), (c AND e)) could still apply in different contexts.  

**Supporting Trajectory ID:** H18.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
- **Observations**: The only true fact is `a` (first order). All other facts (`b`, `c`, `d`, `e`, `f`) are false. The submission "Free shipping" was incorrect, ruling it out for this case.  
- **Untested Possibilities**: The correct promotion could be "Double points" (if `a` maps to it) or "No promotion" (if no conditions apply).  
- **Rules Out**: "Free shipping" is invalid here due to missing prerequisites (e.g., no store-brand items or weekend placement).  
- **Guidance**: When `a` is true and all other facts are false, prioritize "Double points" or "No promotion" over "Free shipping".  
- **Unresolved Alternatives**: Cannot confirm if "Double points" is the correct label without further feedback.  

**Cited Trajectory**: H19 (incorrect "Free shipping" submission).
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are true, but `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are false.  
  - `f` (weekend) is false (order on Wednesday).  
  - The order channel (`c`) is true (app), but this alone does not trigger a promotion.  

- **Condition Analysis**:  
  - Any promotion requiring `d` (subtotal ≥ CNY 200) or `e` (store-brand item) is ruled out.  
  - No promotion applies if all three conditions (unspecified in this case) are false, defaulting to **"No promotion"**.  

- **Unresolved Alternatives**:  
  - The exact conditions for "Double points" or "CNY 20 off" remain unclear, but they likely require unmet criteria (e.g., higher subtotal, store-brand items).  

**Guidance**: For future cases, prioritize checking `d` and `e` first, as their falsity here directly excludes promotions. If `a`, `b`, and `c` are true but no other conditions are met, "No promotion" is the default.
</trajectory_skill>