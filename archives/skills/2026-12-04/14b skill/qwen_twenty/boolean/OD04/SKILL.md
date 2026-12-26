<trajectory_skill id="H01">


**Skill:**  
If the customer's first order (a=1) and includes a store-brand item (e=1), then "Double points" applies. The order's subtotal (d=86 < 200) and non-weekend placement (f=Wednesday) rule out "Free shipping" and "CNY 20 off" conditions. Since "No promotion" was incorrectly submitted, the correct promotion is **"Double points"**.  

**Unresolved alternatives:**  
- The exact grouping of facts into conditions is unclear. For example, whether "a AND e" or "a AND b" triggers "Double points" requires further data.  
- Trajectory H01 confirms that a=1 and e=1 are sufficient to override the default, but other conditions (e.g., b=1 and c=1) may also apply.  

**Instance-specific guidance:**  
Prioritize conditions involving a=1 (first order) and e=1 (store-brand item) when evaluating promotions. Avoid assuming "No promotion" if any condition is met.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
If the customer's first order (a) and merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**. This is supported by trajectory **H02**, where `prior_completed_orders = 0` (a) and `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d) were true, and the correct label was **"CNY 20 off"**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `b AND c` for "Double points" or `e OR f` for "Free shipping") remain untested in this case, as `membership_status = "Regular customer"` (b is false), `order_channel = "Website"` (c is false), and `product_brands = "Third-party brands only"` (e is false), `order_day = "Wednesday"` (f is false).  
- The exact structure of the three conditions is not fully determined by this single example.  

**Instance-Specific Guidance:**  
Prioritize checking for `a AND d` (first order + subtotal ≥ CNY 200) to apply **"CNY 20 off"**. If false, evaluate other conditions sequentially.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Future Cases

**Observations from this instance:**
- The customer's first order (`a = true`).
- Order placed via the app (`c = true`).
- Order day is Saturday (`f = true`).
- Submitted label `"No promotion"` was incorrect.

**Inferred Rule:**
If a customer places their **first order** (`a = true`) **via the app** (`c = true`), the promotion is **"Double points"**, regardless of other factors like order day or subtotal.

**Supporting Evidence:**
- The submitted `"No promotion"` was ruled out by feedback, implying a promotion applied.
- The combination of `a` and `c` being true likely triggered a promotion (e.g., "Double points").
- Other conditions (`d`, `e`) were false, so they did not override this.

**Unresolved Alternatives:**
- The exact structure of the three ordered conditions is unknown. For example, the promotion "Free shipping" might be tied to `f = true` (Saturday), but it was not selected here, suggesting `a AND c` took precedence.
- Other conditions (e.g., `d` or `e`) might still apply in different cases but were not triggered here.

**Instance-Specific Guidance:**
- Prioritize `a` and `c` in future cases involving first-time app users.
- If `a` and `c` are both true, apply **"Double points"** unless a higher-priority condition (e.g., `d AND e`) is met.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
When the customer is a **Member** (b), has a merchandise subtotal of **≥ CNY 200** (d), and the order includes a **store-brand item** (e), the promotion **"Double points"** applies.  

**Observations**:  
- **Confirmed**: The submitted label "Double points" is correct for this case.  
- **Condition Logic**: The first true condition likely combines **b AND d**, as these facts are true here and map to "Double points."  
- **Unresolved Alternatives**: Other conditions (e.g., involving **e** or **f**) are untested in this case and could map to different labels.  

**Instance-Specific Guidance**:  
- Prioritize checking **b AND d** first for "Double points."  
- The presence of **e** (store-brand item) and **f** (weekend) remains untested in this example.  
- Avoid assuming exclusivity of facts (e.g., "only" b and d trigger this promotion).  

**Supporting Trajectory ID**: H04.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
# Skill for Instance H05

**Observations:**  
- The order was placed via the app (`c = true`), with a subtotal ≥ CNY 200 (`d = true`), and included a store-brand item (`e = true`).  
- However, the customer is a "Regular customer" (`b = false`) and has prior orders (`a = false`).  

**Condition Analysis:**  
1. **Condition 1:** `a AND d` (First order + subtotal ≥ 200) → `false` (a is false).  
2. **Condition 2:** `b AND e` (Member + store-brand item) → `false` (b is false).  
3. **Condition 3:** `c AND b` (App + member) → `false` (b is false).  

**Conclusion:**  
All three conditions are false, so the default "No promotion" applies.  

**Unresolved Alternatives:**  
- The promotion logic may prioritize different fact combinations (e.g., `c AND d` for app + subtotal ≥ 200), but this case rules out conditions requiring `b` (membership).  
- Future cases should test if `c AND d` or `e AND f` (store-brand + weekend) could trigger promotions independently.  

**Instance-Specific Guidance:**  
- If the customer is a non-member (`b = false`) and has prior orders (`a = false`), promotions requiring `a` or `b` will not apply.  
- Verify if other conditions (e.g., `c AND d`) are explicitly excluded in this instance's rule set.
```
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the customer's first order (a is true), apply "Double points" regardless of other factors. This is supported by trajectory H06, where `prior_completed_orders = 0` (a = true) triggered "Double points" despite false membership status (b), non-app channel (c), and low subtotal (d). Unresolved: Whether other conditions (e.g., store-brand items or weekend orders) could also trigger "Double points" in different scenarios.  

**Instance-specific guidance:**  
Prioritize condition `a` (first order) as the primary trigger for "Double points". Alternative explanations (e.g., store-brand items or weekend orders) remain untested in this case.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the merchandise subtotal before discounts (d) is ≥ CNY 200, the promotion is **"Free shipping"**, regardless of other factors. This overrides conditions like being a first order (a) or membership status (b).  

**Observations:**  
- This order satisfies **d (CNY 218)** and **e (store-brand item)**, but the first applicable condition (d) triggers **"Free shipping"**, not **"Double points"**.  
- The submitted **"Double points"** was incorrect because the priority condition (d) was met first.  

**Unresolved Alternatives:**  
- The exact ordering of conditions is critical. If **"Double points"** were tied to a different condition (e.g., a AND b), it might still apply if **d** were not the first checked condition. However, the feedback confirms **d** takes precedence here.  

**Instance-Specific Guidance:**  
Always prioritize checking **d (subtotal ≥ CNY 200)** first, as it directly maps to **"Free shipping"** in this case.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
- **Observation**: When `membership_status = "Member"` (fact **b**), the promotion is **"Double points"**.  
- **Supporting Trajectory**: H08 (correct submission).  
- **Untested Possibilities**: Other conditions (e.g., `e` or `d`) might also trigger promotions, but **b** is prioritized in this case.  
- **Unresolved Alternatives**: The exact structure of the three conditions is unclear, but **b** is confirmed to map to **"Double points"**. Avoid assuming exclusivity unless further data confirms it.  

**Guidance**:  
If `membership_status = "Member"`, apply **"Double points"** unless a higher-priority condition (e.g., `a` or `c`) is met.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09**  
When a customer is a first-time order (a) **and** a "Member" (b), the promotion is **"Double points"**. This overrides other conditions like subtotal thresholds (d) or weekend placements (f), which were incorrectly applied in the submission.  

**Evidence**:  
- Trajectory H09 confirms a= true, b= true, d= true, f= true.  
- The submission of "CNY 20 off" (likely based on d) was incorrect, ruling out that condition for this case.  
- The correct promotion hinges on the combination of a and b, which are both true here.  

**Unresolved Alternatives**:  
- The exact grouping of facts into conditions (e.g., whether d is paired with e or standalone) remains unclear.  
- Other conditions (e.g., f with c) are untested in this case.  

**Future Guidance**:  
Prioritize checking for a (first order) and b (member) first, as their combination triggers "Double points" and overrides other promotions.
</trajectory_skill>

<trajectory_skill id="H10">


**Provisional Skill for Instance H10**  
If the customer is a **Member**, placed the order via the **App**, and the order includes a **store-brand item**, apply **Double points** (Condition 1). This combination is true here (b, c, e) and overrides the default "No promotion".  

**Unresolved Alternatives**:  
- The **Saturday** order day (f) and **App** usage (c) could also trigger **Free shipping** if paired with another fact.  
- The **membership status** (b) and **order channel** (c) might alternatively map to **CNY 20 off**.  

**Evidence Rules Out**:  
- The default "No promotion" is invalid here due to the true combination of b, c, and e.  

**Supporting Trajectory ID**: H10 (feedback confirms "No promotion" is incorrect).
</trajectory_skill>

<trajectory_skill id="H11">


**Skill for Instance H11:**  
When a customer is a **first-time order** (a) and a **Member** (b), the promotion **"Double points"** applies. This combination of facts (a AND b) triggers the first condition, overriding the default "No promotion."  

**Observations:**  
- **a (true)**: First order (prior_completed_orders = 0).  
- **b (true)**: Membership status is "Member."  
- **e (true)**: Includes a store-brand item.  
- **f (true)**: Order placed on Saturday.  

**Unresolved Alternatives:**  
- Other conditions (e.g., e AND f) could also be true, but the first true condition (a AND b) takes precedence.  
- The exact mapping of conditions to labels (e.g., "Double points") is inferred from the feedback that "No promotion" is incorrect.  

**Future Guidance:**  
If a customer is a first-time member (a AND b), apply **"Double points"** regardless of other facts (e.g., store-brand items or weekend orders).
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12**  
If the order includes a store-brand item **and** was placed on a weekend (facts **e** and **f**), the promotion is **"Free shipping"**. This condition takes precedence over others (e.g., "CNY 20 off" or "Double points") based on the evaluation order. The submitted label "CNY 20 off" was incorrect because the triggering condition for "Free shipping" (e AND f) was met first.  

**Unresolved Alternatives**:  
- The order's subtotal (CNY 86) disqualifies promotions requiring **d** (≥CNY 200).  
- The correct evaluation order of conditions is not explicitly known, but **e AND f** likely precedes conditions involving **b** and **c**.  

**Instance-Specific Guidance**:  
Prioritize checking for **e AND f** (store-brand item + weekend order) first. If true, apply **"Free shipping"**. Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the customer's first order (a) and the order includes a store-brand item (e), the promotion is "Double points". This combination is supported by trajectory H13, where a=TRUE and e=TRUE, overriding the default "No promotion".  

**Unresolved alternatives:**  
Other conditions (e.g., d AND e or a AND d) could also trigger promotions, but insufficient data rules out these possibilities here.  

**Instance-specific guidance:**  
Prioritize checking for a=TRUE and e=TRUE first, as this directly maps to "Double points" in this case.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14**  
When an order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item (conditions `d` and `e`), the promotion applied is **"Double points"**.  

- **Supporting evidence**: Trajectory H14 confirms this combination triggers "Double points" (correct submission).  
- **Untested possibilities**: Other promotions (e.g., "CNY 20 off" or "Free shipping") might apply under different fact combinations not observed here.  
- **Rules out**: The current evidence does not support "Double points" being tied to app usage (`c`), weekends (`f`), or membership status (`b`).  

**Future guidance**: Prioritize checking `d` and `e` together for "Double points" in similar cases.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
Observations establish that when `a` (first order), `c` (app), `d` (subtotal ≥ CNY 200), and `f` (weekend) are all true, the promotion is **not** "No promotion." The false submission of "No promotion" indicates a condition involving these facts (e.g., `d AND f` for weekend + subtotal threshold) or a combination with `a` and `c` (e.g., first-time app users). Unresolved alternatives include whether the promotion is "CNY 20 off" (common for weekend + subtotal), "Double points" (first-time app users), or "Free shipping" (subtotal ≥ 200). Trajectory H15 confirms that the default is invalid here, but the exact condition remains ambiguous. Future cases should prioritize checking `d AND f` or `a AND c` if applicable.  

**Unresolved Alternatives**:  
- Whether the promotion is triggered by `d AND f` (weekend + subtotal) or `a AND c` (first-time app users).  
- No evidence rules out "Free shipping" (which could apply to `d` alone).
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance H16

**Observations Establish:**  
- The order qualifies for **a = true** (first order), **b = true** (member), **c = true** (app), **d = true** (subtotal ≥ CNY 200), **e = true** (store-brand item), and **f = false** (weekday).  
- The correct label was **"No promotion"**, implying **all three conditions** (not explicitly defined in the task) evaluated to **false** for this order.  

**Untested Possibility:**  
- The three conditions might involve combinations like **(a AND b AND c)**, **(d AND e AND f)**, or **(NOT f AND ...)**. However, since the default was applied, these conditions must have been **false** in this case.  

**Evidence Rules Out:**  
- Any condition that would be **true** here (e.g., **(a AND b)** or **(d AND e)**) is **not** among the three conditions, as the default was used.  

**Instance-Specific Guidance:**  
If an order is placed on a **weekday** (f = false) and satisfies **a, b, c, d, e** (first order, member, app, subtotal ≥ CNY 200, store-brand item), **no promotion** is applied unless the three conditions explicitly include a rule that overrides this.  

**Unresolved Alternatives:**  
The exact definitions of the three conditions remain unknown, but they must **exclude** this scenario to trigger the default. Further data would be needed to refine the conditions.  

```markdown
**Skill:**  
If the order is placed on a weekday (f = false) and meets all other baseline criteria (a, b, c, d, e), but none of the three conditions are satisfied, apply the default "No promotion".
```
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
When a customer has a first order (a), uses the app (c), and meets the subtotal threshold (d), but lacks membership (¬b), store-brand items (¬e), and places the order on a weekday (¬f), the default "No promotion" applies. This case confirms that the combination of a, c, and d alone is insufficient to trigger any promotion, as the three conditions likely required additional factors (e.g., membership, store-brand items, or weekend placement). Future cases with similar a, c, d facts but missing other key elements should default to "No promotion" unless further conditions are known.  

**Unresolved Alternatives:**  
The exact conditions mapping to promotions remain ambiguous. For example, if "Free shipping" required (d AND c), it would have applied here, but the feedback rules this out. Thus, the three conditions must exclude combinations like (a AND d) or (c AND d). Alternative explanations for the default are possible, but this observation confirms the exclusion of promotions tied to a, c, and d without additional factors.  

**Supporting Trajectory ID:** H17
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18:**
- **Observations:** All six facts (a–f) are false or unmet (e.g., `prior_completed_orders = 0` → a is true, but `membership_status = "Regular customer"` → b is false; `order_channel = "Website"` → c is false; `subtotal = 86` → d is false; `product_brands = "Third-party brands only"` → e is false; `order_day = "Wednesday"` → f is false).
- **Untested Possibility:** No condition is triggered, so the default applies.
- **Evidence Rules Out:** "Free shipping" is incorrect because none of the conditions for promotions are met.
- **Provisional Rule:** If **none** of the three ordered conditions are satisfied (e.g., all facts are false or unmet), apply the default label **"No promotion"**.  
- **Unresolved Alternatives:** The exact structure of the three conditions is unknown, but this case confirms the default applies when all facts fail to meet any condition.  
- **Instance-Specific Guidance:** Prioritize checking whether any condition (e.g., `a AND e`, `d OR f`, etc.) is satisfied; if not, default to "No promotion".
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the customer is a *Member* (b) **and** the order includes a store-brand item (e), apply **"Double points"**.  

**Observations from H19:**  
- **b (Member)** and **e (store-brand item)** are both true → triggers "Double points".  
- Other facts (d, f) are also true but not required for this condition.  

**Unresolved Alternatives:**  
- No evidence rules out that other conditions (e.g., involving d or f) might also apply.  
- The order was placed on Saturday (f) and subtotal ≥ CNY 200 (d), but these were not part of the winning condition here.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **b AND e** for "Double points". If multiple conditions are possible, use the first true one in the ordered list.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the order was placed via the app **and** on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H20 confirms that **(c: App + f: Weekend)** triggers "Free shipping" (correct submission).  
- Other facts (a: first order, e: store-brand item) are true but not part of the first condition evaluated.  
- **Unresolved alternatives:** The exact structure of the three conditions is not fully determined (e.g., whether "store-brand item" or "membership status" plays a role in other conditions).  

**Instance-specific guidance:**  
Prioritize checking **(App + Weekend)** first. If true, apply "Free shipping" regardless of other factors.
</trajectory_skill>