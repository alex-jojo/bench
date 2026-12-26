<trajectory_skill id="H01">


**Provisional Skill for Instance H01**  
- **Established**: When `a` (first order) and `d` (subtotal ≥ CNY 200) are true, the promotion is **"Double points"**, not **"Free shipping"**.  
- **Ruled Out**: The combination of `a`, `d`, and `e` (store-brand item) does **not** trigger **"Free shipping"** in this case.  
- **Unresolved**: Whether `e` (store-brand item) alone or with other facts (e.g., `f` for weekend) could still apply to **"Free shipping"** remains untested.  

**Instance-Specific Guidance**:  
- **Default to "Double points"** if `a` and `d` are true.  
- **Avoid assuming** `e` alone or with `a`/`d` triggers **"Free shipping"**.  
- **Test other conditions** (e.g., `c`/`f`) for **"Free shipping"** in future cases.  

**Cited Trajectory**: H01 (incorrect submission of **"Free shipping"**).
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When the customer's first order (a = true), even if other conditions are unmet, the promotion "Double points" applies. This overrides the default "No promotion" because condition 1 (a) is true.  

**Observations:**  
- Only **a** is true (prior_completed_orders = 0).  
- All other facts (b–f) are false.  
- The incorrect submission of "No promotion" failed to recognize that **a alone** satisfies a condition (likely mapped to "Double points").  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") remains unclear without explicit rules.  
- Other conditions might involve combinations of facts not tested here (e.g., e + d for "Free shipping").  

**Instance-Specific Guidance:**  
Always check if **a** (first order) triggers a standalone promotion, even if other criteria (e.g., subtotal, membership) are unmet.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
If the customer is a **Member** and the merchandise subtotal is **≥ CNY 200**, apply **"CNY 20 off"**.  

**Observations from H03:**  
- **b (Member)** and **d (subtotal ≥ 200)** are true, triggering "CNY 20 off" as the first applicable condition.  
- Other facts (e.g., store-brand item, order channel, order day) are irrelevant here because the first condition is met.  

**Unresolved Alternatives:**  
- The order of conditions could vary (e.g., if "store-brand item + weekend" were checked first, the result might differ).  
- No evidence rules out that other combinations (e.g., "Member + store-brand item") might also trigger "CNY 20 off" in other cases.  

**Instance-Specific Guidance:**  
Prioritize **b AND d** for "CNY 20 off" unless overridden by a higher-priority condition.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill for Instance H04**  
If the order was placed on **Saturday or Sunday (f = true)**, the promotion is **"Free shipping"**, regardless of membership status (b) or app usage (c). This overrides any earlier conditions (e.g., "Double points" from b AND c).  

**Evidence**:  
- Trajectory H04: `order_day = Saturday` (f = true) triggered **Condition 3** (`e OR f`), leading to **"Free shipping"**, not "Double points".  
- The submitted "Double points" was incorrect because **Condition 1** (a = false) and **Condition 2** (d = false) were false, but **Condition 3** was true.  

**Unresolved Alternatives**:  
- The exact mapping of facts to conditions (e.g., whether Condition 2 uses `b AND c AND d` or another combination) remains untested.  
- Future cases must prioritize checking **f (weekend)** and **e (store-brand item)** first, as they may override other promotions.  

**Instance-Specific Guidance**:  
- When `f = true`, select **"Free shipping"** unless a higher-priority condition (not tested here) applies.  
- Avoid assuming "Double points" from b AND c if `f` is true.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
If the order subtotal is ≥ CNY 200 **and** placed on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H05 confirms that **d (subtotal ≥200)** and **f (weekend order)** together trigger "Free shipping" (correct submission).  
- Other facts (a, b, c, e) are not part of this condition but may map to other promotions (e.g., "CNY 20 off" for first-order members, "Double points" for app orders or store-brand items).  

**Unresolved Alternatives:**  
- No evidence yet confirms whether "Free shipping" requires **only** weekend placement or if other factors (e.g., membership, channel) could override it.  
- The exact priority of conditions (e.g., whether "weekend + subtotal" takes precedence over "member + first order") remains untested in this instance.  

**Future Guidance:**  
Check for **d AND f** first. If true, apply "Free shipping". Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Future Cases:**

If the customer's first order (a) is true, apply **"Double points"** promotion. This is supported by trajectory H06, where a=1 (first order), b=1 (member), c=1 (app), and the correct label was "Double points". Since conditions are evaluated in order, the first true condition (here, a) determines the promotion, regardless of other facts. 

**Unresolved Alternatives:**  
- It is unclear if other combinations (e.g., b + c) could also trigger "Double points" if a were false.  
- The exact structure of the three conditions (e.g., which facts are grouped in each) remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize checking condition **a** (first order) first. If true, apply "Double points" immediately. If false, proceed to evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
- **Observations**:  
  - `d` (subtotal ≥ CNY 200) is **true**, but other facts (`a`, `b`, `c`, `e`, `f`) are **false**.  
  - The correct label was "No promotion," indicating none of the three conditions were satisfied.  

- **Inference**:  
  - A promotion requiring `d` alone (e.g., "Free shipping" for subtotal ≥ 200) is **not** sufficient here.  
  - The conditions likely require **additional facts** (e.g., `a` OR `b` OR `c` OR `e` OR `f`) to trigger a promotion.  

- **Unresolved Alternatives**:  
  - The exact combination of facts in the three conditions is unknown. For example, a condition might require `d` AND `c` (app + subtotal ≥ 200), which fails here because `c` is false.  
  - The default "No promotion" applies when **none** of the three conditions are met.  

- **Guidance**:  
  - Prioritize checking if `d` is paired with other facts in the conditions. If not, default to "No promotion."  
  - Example: If a condition requires `d` AND `b` (member + subtotal ≥ 200), this case fails because `b` is false.  

**Trajectory ID**: H07
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
When the order is placed via **App** (c) **and** on a **weekend** (f), the promotion is **"CNY 20 off"**, not "Double points".  

**Observations:**  
- **Trajectory H08** confirms:  
  - `order_channel = "App"` (c is true)  
  - `order_day = "Saturday"` (f is true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 86` (d is false)  
  - `product_brands = "Third-party brands only"` (e is false)  
  - `prior_completed_orders = 0` (a is true)  
  - `membership_status = "Member"` (b is true)  

**Condition Evaluation:**  
1. **Condition 1** (c AND f): **True** → Triggers **"CNY 20 off"**.  
   - Overrides other conditions.  
2. **Condition 2** (a AND b): **True** but **not evaluated** due to Condition 1.  
3. **Condition 3** (d OR e): **False**.  

**Unresolved Alternatives:**  
- The mapping of "Double points" to (a AND b) is **not confirmed** here, as the correct label is determined by Condition 1.  
- Future cases must prioritize **Condition 1 (c AND f)** over other conditions when both are true.  

**Instance-Specific Guidance:**  
- **Always check** if `order_channel = "App"` and `order_day = Saturday/Sunday` first. If true, apply **"CNY 20 off"** immediately.  
- Do **not** assume "Double points" applies to first-time members (a AND b) unless Condition 1 is explicitly false.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09:**  
The customer qualifies for **"Double points"** because they are a **first-time order** (a) and a **Member** (b). These two facts trigger the first condition, overriding the default "No promotion." The submitted label "No promotion" is incorrect because the conditions are met.  

**Untested Possibilities:**  
- Whether other conditions (e.g., c AND d for "Free shipping") might also apply but are irrelevant since the first condition takes precedence.  
- The exact structure of the three conditions is unknown, but the evidence rules out "No promotion" due to the truth of a and b.  

**Supporting Trajectory IDs:** H09 (feedback confirms "No promotion" is incorrect).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
- **Observations**:  
  - The customer’s **first order** (a = true) and **subtotal ≥ CNY 200** (d = true) triggered **"Double points"**.  
  - Other facts (b = false, c = false, e = false, f = false) were irrelevant here.  
- **Provisional Rule**:  
  If **a AND d** are true, apply **"Double points"**.  
- **Unresolved Alternatives**:  
  - No evidence rules out other combinations (e.g., "CNY 20 off" or "Free shipping") for cases where **a AND d** are true but other facts vary.  
  - The conditions for the other promotions remain undefined.  
- **Supporting Trajectory**: H10 (correct submission).  

**Future Guidance**:  
Prioritize **a AND d** for "Double points" unless contradicted by later conditions.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the order is placed via the app **and** on a weekend (Saturday/Sunday), apply **Double points**.  

**Observations from H11:**  
- Fact **c** (App) and **f** (Saturday) are true.  
- These facts trigger the first condition, leading to "Double points".  
- Other facts (a, b, d, e) are false and thus irrelevant here.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., "CNY 20 off" or "Free shipping") using different fact combinations.  
- The exact structure of the three conditions remains unspecified, but this trajectory confirms one valid path.  

**Instance Guidance:**  
Prioritize conditions involving **c (App)** and **f (Weekend)** for "Double points" when both are true.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the customer's first order (a), is a member (b), and includes a store-brand item (e), then **"Double points"** applies.  

**Observations:**  
- Trajectory H12 confirms that **a, b, and e** being true triggers **"Double points"**.  
- Other conditions (e.g., involving **c** or **d**) are not tested here, as **d** (subtotal ≥ CNY 200) and **f** (weekend) are false.  
- The default **"No promotion"** remains untested in this case.  

**Unresolved Alternatives:**  
- It is unclear if **a, b, e** is the only condition for **"Double points"** or if other combinations (e.g., **a + c + e**) could also apply.  
- Further data would be needed to confirm exclusivity of this condition.  

**Instance-Specific Guidance:**  
Prioritize checking **a, b, e** for **"Double points"** in future cases. If false, evaluate other conditions based on available facts.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
**Observation:** When a customer is a *Member* (b) and placed the order via the *App* (c), the promotion "CNY 20 off" is applied.  

**Supporting Evidence:**  
- In H13, `membership_status = "Member"` (b = true) and `order_channel = "App"` (c = true).  
- The submitted label "CNY 20 off" was confirmed correct, indicating the first condition (likely `b AND c`) triggered this promotion.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `d AND e` for "Free shipping" or `f` for "Double points") may exist but were not evaluated here, as the first condition was true.  
- The exact mapping of remaining facts to conditions remains untested.  

**Instance-Specific Guidance:**  
- For future cases, prioritize checking if `b AND c` are true first. If so, apply "CNY 20 off" immediately.  
- If `b AND c` are false, proceed to evaluate other conditions using the remaining facts.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14:**

- **Observations:**  
  - The order qualifies for **fact d** (subtotal ≥ CNY 200) and **fact e** (includes store-brand item).  
  - The customer is a **Member** (**fact b**), but the order was placed via **Website** (**fact c** is false).  
  - The order was placed on **Wednesday** (**fact f** is false).  

- **Condition Analysis:**  
  - The submitted label **"Double points"** is incorrect. This suggests that **Condition 1** (likely involving **a** and **b**) does not apply here.  
  - **Condition 2** (e.g., **d** and **e**) might trigger **"Free shipping"** (as subtotal ≥ 200 and store-brand item present).  
  - **Condition 3** (e.g., **b** and **c**) is invalid because **c** is false.  

- **Unresolved Alternatives:**  
  - The **default** promotion ("No promotion") is only used if all three conditions are false.  
  - **"CNY 20 off"** could apply if **d** and **f** are true (but **f** is false here).  

- **Instance-Specific Guidance:**  
  Prioritize **"Free shipping"** if **d** and **e** are true, unless another condition overrides it. Avoid assuming **"Double points"** applies without **c** (app channel).  

**Supporting Trajectory ID:** H14.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Future Cases:**

- **Observations from H15:**  
  The customer is a **Member** (b), placed the order via **App** (c), and has a **merchandise subtotal ≥ CNY 200** (d). However, the order includes **third-party brands only** (e is false) and was placed on **Saturday** (f is true). The submitted label **"CNY 20 off"** was incorrect.  

- **Key Inference:**  
  The first condition likely prioritizes **(b AND c)** (Membership + App) over **(a AND d)** (First order + Subtotal ≥ 200). This implies **"Double points"** (not "CNY 20 off") is the correct promotion when **(b AND c)** is true.  

- **Unresolved Alternatives:**  
  - It’s unclear if **(d)** alone (Subtotal ≥ 200) maps to **"Free shipping"** or **"CNY 20 off"**.  
  - The role of **(f)** (Weekend) is untested here, as **(e)** (Store-brand item) was false.  

- **Instance-Specific Guidance:**  
  Prioritize **(b AND c)** → **"Double points"** if true. If false, evaluate **(a AND d)** → **"CNY 20 off"** or **(d)** → **"Free shipping"**.  

**Cite:** H15 confirms **(b AND c)** overrides **(a AND d)** in promotion selection.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Instance H16**  
- **Observations**: The order is from a first-time member (`a` and `b` true), placed on a weekend (`f` true), but via the website (`c` false) and with a low subtotal (`d` false) and third-party brands (`e` false).  
- **Confirmed**: The promotion is **not** "No promotion" (as feedback ruled it out).  
- **Possible Conditions**:  
  - A condition combining `a` and `b` (first-time member) might trigger "Double points."  
  - A condition involving `f` (weekend) might trigger "Free shipping."  
- **Unresolved**: The exact condition (e.g., `a ∧ b` vs. `f`) is unclear. Further data is needed to distinguish between these possibilities.  
- **Action**: For future cases, prioritize promotions tied to `a ∧ b` or `f` if applicable.  

**Example**:  
If `a ∧ b` → "Double points"  
If `f` → "Free shipping"  
Default: "No promotion"  

**Trajectory ID**: H16 (feedback confirms "No promotion" is invalid).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Future Cases

**Observation**: When a customer is a *Member* (b) and the merchandise subtotal is ≥ CNY 200 (d), the promotion applied is **"Double points"**, not **"CNY 20 off"**. This contradicts the incorrect submission in **H17**, where "CNY 20 off" was chosen but ruled out.

**Supporting Evidence**:  
- **H17** input confirms:  
  - `membership_status: "Member"` (b = true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping: 218` (d = true)  
  - `order_channel: "App"` (c = true)  
  - `product_brands: "Third-party brands only"` (e = false)  
  - `order_day: "Wednesday"` (f = false)  
  - `prior_completed_orders: 2` (a = false)  

- The conditions must use **each fact exactly once** across the three conditions.  
- If **Condition 1** is `(b AND d)` (Member + subtotal ≥ 200), it is **true** in H17 and would map to **"Double points"**.  
- The user’s submission of **"CNY 20 off"** was incorrect, confirming that **Condition 1** does not map to that label.  

**Unresolved Alternatives**:  
- Other conditions (e.g., `c AND d` for "Free shipping") are not tested in H17 and remain plausible in other cases.  
- The exact mapping of conditions to labels is not fully determined by H17 alone.  

**Guidance**:  
- Prioritize **(b AND d)** as a high-priority condition for "Double points" when applicable.  
- Avoid assuming "CNY 20 off" applies to Member + subtotal ≥ 200 without further validation.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
When an order includes a store-brand item (`e`) and is placed on a weekend (`f`), apply **"CNY 20 off"**.  

**Observations from H18:**  
- `e` (store-brand item) and `f` (Saturday) are both true → triggers **"CNY 20 off"**.  
- Other conditions (e.g., `a` and `d` being true) are irrelevant due to evaluation order.  

**Unresolved Alternatives:**  
- Cannot confirm if other combinations (e.g., `a` + `d` → "Free shipping") are valid without testing.  
- No evidence rules out overlapping conditions (e.g., `e` + `f` + `a` + `d`).  

**Instance-Specific Guidance:**  
Prioritize `e` AND `f` for **"CNY 20 off"**. If this condition is false, evaluate subsequent conditions in order.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill for Instance H19

**Observation:**  
The order includes a store-brand item (`e = true`) but was placed on **Wednesday** (`f = false`). None of the three conditions (which likely involve combinations of `a`, `b`, `c`, `d`, `e`, and `f`) were met, resulting in the default label **"No promotion"**.

**Key Inference:**  
- A store-brand item (`e`) is part of **one condition** (likely paired with `f` for weekend orders).  
- Since `f = false`, this condition fails.  
- Other conditions (e.g., `a AND d`, `b AND c`) also fail due to `a = false`, `b = false`, `c = false`, `d = false`.  

**Unresolved Alternatives:**  
- The three conditions could involve different fact pairings (e.g., `e AND d`, `a AND b`, `c AND f`), but the evidence here **does not confirm** which specific combinations are used.  
- The default label **"No promotion"** is applied when **none of the three conditions** are satisfied.  

**Instance-Specific Guidance:**  
For future cases:  
- Check if the order includes a store-brand item (`e`) **and** meets another fact (e.g., weekend placement `f`, high subtotal `d`, or app usage `c`).  
- If `e` is true but no other condition is met, the default **"No promotion"** likely applies.  

**Cited Trajectory ID:** H19
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the order was placed via the app (`c = true`) **and** the merchandise subtotal is ≥ CNY 200 (`d = true`), apply **"Free shipping"**. This takes precedence over other conditions.  

**Observations**  
- `c` (app) and `d` (subtotal ≥ 200) are both true.  
- The submitted label "Double points" was incorrect because the first applicable condition (app + subtotal) triggers "Free shipping" instead.  

**Unresolved Alternatives**  
- The exact grouping of facts into conditions is inferred based on this case. Other combinations (e.g., `e` + `f` for "Double points") may still apply in different scenarios but are overridden here.  

**Instance-Specific Guidance**  
Prioritize conditions that combine `c` (app) and `d` (subtotal) for "Free shipping" when both are true.
</trajectory_skill>