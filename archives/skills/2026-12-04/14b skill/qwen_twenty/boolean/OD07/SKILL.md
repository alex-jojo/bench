<trajectory_skill id="H01">


**Skill:**  
If a customer is a first-time order (a) and a member (b), and the order was placed via the app (c), but the subtotal is under CNY 200 (d false) and no store-brand items (e false), the promotion is **"CNY 20 off"** (condition 2). This applies because condition 1 (d and f) is false (d: 86 < 200, f: Wednesday), and condition 3 (c and e) is false (e: third-party brands). Trajectory H01 confirms this.  

**Unresolved Alternatives:**  
- Could condition 2 be triggered by other fact combinations (e.g., b and c alone)?  
- What if condition 2 uses only b (member) instead of a and b?  

**Instance-Specific Guidance:**  
- Prioritize condition 2 (a AND b) for "CNY 20 off" when d, e, f are false.  
- Ensure all six facts are uniquely assigned across conditions (e.g., condition 1: d AND f; condition 3: c AND e).
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When the merchandise subtotal is ≥ CNY 200 (fact **d**), the promotion applied is **"Free shipping"**. This overrides the default "No promotion" even if other facts (e.g., order channel, membership) are false.  

**Observations from H02:**  
- Fact **d** is true (subtotal = CNY 218).  
- All other facts (**a, b, c, e, f**) are false.  
- The correct label is **"Free shipping"**, not "No promotion" (as submitted).  

**Unresolved Alternatives:**  
- The specific condition(s) mapping to "Free shipping" are not fully specified in the task definition.  
- Other promotions (e.g., "Double points," "CNY 20 off") may require additional facts not present here.  

**Instance-Specific Guidance:**  
Prioritize fact **d** (subtotal ≥ CNY 200) as a standalone trigger for **"Free shipping"**. If no other conditions are met, default to "No promotion" only if **d** is false.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Future Cases in This Instance:**

- **Observation:** When an order includes a store-brand item (e) and was placed on a weekend (f), **Free shipping** is applied, not "Double points."  
- **Untested Possibility:** The promotion for "Double points" may require a different combination of facts (e.g., membership and app usage).  
- **Evidence Rules Out:** The combination of being a member (b) and a first-time order (a) alone does not trigger "Double points" in this instance.  
- **Alternative Explanation:** The correct promotion depends on the **order of conditions**—if the condition "e AND f" (store-brand + weekend) is evaluated before "a AND b" (first order + member), it takes precedence.  

**Instance-Specific Guidance:**  
Check if the order includes a store-brand item **and** was placed on a weekend first. If true, apply **Free shipping**. Otherwise, evaluate other conditions.  

**Unresolved Alternatives:**  
The exact order of conditions and the criteria for "Double points" remain unclear. Further data is needed to confirm if "Double points" requires app usage (c) or other factors.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the order is the customer's first (a) and includes a store-brand item (e), apply **"CNY 20 off"**. This is supported by trajectory **H04**, where these facts were true, and the correct label was **"CNY 20 off"**.  

**Unresolved Alternatives:**  
- The conditions might prioritize **a** alone (first order) over **e** (store-brand item) or **f** (weekend), but this example does not confirm whether **e** or **f** are part of the same condition.  
- Other condition structures (e.g., **a AND f**, **e AND f**) could also trigger **"CNY 20 off"** in this case, but no conflicting data is present.  

**Instance-Specific Guidance:**  
Prioritize **a** (first order) and **e** (store-brand item) as key triggers for **"CNY 20 off"**. Avoid assuming weekend (f) is directly linked to this promotion unless additional data confirms it.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
When a customer has prior orders (¬a), is a regular customer (¬b), uses the app (c), has a subtotal ≥ CNY 200 (d), includes a store-brand item (e), and orders on a weekday (¬f), **no promotion** applies. This is because all three conditions (likely structured as: 1. a; 2. b ∧ e; 3. c ∧ d ∧ f) are false, triggering the default.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is inferred but not confirmed. Other combinations (e.g., conditions involving d alone or c ∧ e) might also explain the outcome.  
- The default promotion is not explicitly defined, so its exact criteria remain unknown.  

**Instance-Specific Guidance:**  
For orders with prior purchases, non-member status, app usage, high subtotal, store-brand items, and weekday placement, default to **"No promotion"** unless additional conditions are explicitly verified.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
If the customer's first order (a), placed via the app (c), and has a merchandise subtotal ≥ CNY 200 (d), then "CNY 20 off" applies. This is confirmed by trajectory H06, where all three facts (a, c, d) were true and the promotion was correctly labeled as "CNY 20 off".  

**Unresolved Alternatives**  
- Other conditions (e.g., combining e and f for "Free shipping") may also apply but are overridden by earlier conditions.  
- The role of membership status (b) and other facts remains untested in this case.  

**Instance-Specific Guidance**  
Prioritize checking the combination of a, c, and d first, as they directly map to "CNY 20 off" in this instance.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
- **Observations**: All three conditions (a–c, d–f, etc.) are false due to:  
  - `a = false` (prior orders = 2).  
  - `b = false` ("Regular customer" ≠ "Member").  
  - `c = false` (order channel = "Website" ≠ "App").  
  - `d = false` (subtotal = CNY 86 < 200).  
  - `e = false` ("Third-party brands only" ≠ "store-brand item").  
  - `f = false` (order day = Wednesday).  
- **Conclusion**: When **no facts are true**, the **default** ("No promotion") applies.  
- **Unresolved Alternatives**: The exact structure of the three conditions is unknown, but they must require **at least one fact to be true** to trigger a promotion.  
- **Guidance**: Always verify all facts against the conditions; if none match, default to "No promotion."  

**Supporting Trajectory**: H07 (incorrect submission of "CNY 20 off" when all facts were false).
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
When an order is placed via the app (`c`) and the merchandise subtotal is ≥ CNY 200 (`d`), the promotion applied is **"Free shipping"**. This combination of facts (`c AND d`) takes precedence over other conditions.  

**Observations from H08:**  
- `c` (app) and `d` (subtotal ≥ 200) are both true.  
- The submitted label **"Double points"** was incorrect, confirming that the correct promotion is **"Free shipping"** for this condition.  
- Other conditions (e.g., `e AND f` for "CNY 20 off") are untested here but remain possible in other scenarios.  

**Unresolved Alternatives:**  
- No evidence rules out that `e AND f` (store-brand + weekend) might also trigger a promotion in other cases.  
- The default label ("No promotion") is not triggered here because `c AND d` is true.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` first for "Free shipping" when both facts are true. Avoid assuming "Double points" applies unless `a` (first order) or `b` (member) are true.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09:**

- **Observations:**  
  - The order was placed on **Saturday** (fact **f** is true).  
  - The customer is a **Member** (fact **b** is true).  
  - The **merchandise subtotal** is **< CNY 200** (fact **d** is false).  
  - No **store-brand items** (fact **e** is false).  
  - The **correct promotion** applied was **"CNY 20 off"**.  

- **Inferred Condition Logic:**  
  The promotion **"CNY 20 off"** is triggered by **Condition 3**, which likely evaluates **(e OR f)**. Since **f** (weekend order) is true, the condition is satisfied, even though **e** (store-brand item) is false.  

- **Unresolved Alternatives:**  
  - The **default** ("No promotion") is ruled out because **Condition 3** is true.  
  - Other conditions (e.g., **a AND b** for "Double points" or **c AND d** for "Free shipping") are false due to **d** being false and **e** being false.  

- **Instance-Specific Guidance:**  
  When **f** (weekend order) is true, and **e** (store-brand item) is false, **"CNY 20 off"** applies if **Condition 3** is structured as **(e OR f)**. This overrides other conditions that depend on **d** or **e**.  

- **Caveats:**  
  This does not confirm whether **Condition 3** is universally **(e OR f)** or a different combination (e.g., **b AND f**). Further data would be needed to distinguish between these possibilities.  

**Trajectory IDs Supporting This Skill:**  
- **H09** (correct submission for "CNY 20 off").
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
When a customer has **no prior orders (a)** and is a **Member (b)**, the promotion **"Double points"** applies, **even if other conditions like weekend ordering (f)** are also true.  

**Evidence**:  
- Trajectory H10 shows **a = true**, **b = true**, and **f = true**.  
- The submitted label **"Free shipping"** was incorrect, confirming that the first true condition (**a AND b**) takes precedence over **f**.  
- The **default** (No promotion) is only used if all three conditions are false.  

**Unresolved Alternatives**:  
- The exact mapping of conditions to labels (e.g., whether "Double points" is tied to **a AND b**) is inferred from this case but requires further validation.  
- Other conditions (e.g., **c**, **d**, **e**) may still influence promotions in other scenarios.  

**Future Guidance**:  
Prioritize checking **a AND b** first for "Double points" in first-time Member orders, regardless of other factors like order day or channel.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
**Skill for Instance H11:**  
If the customer is a **Member** (b) and this is their **first order** (a), apply **Double points**.  

**Observations:**  
- Trajectory H11 confirms that `a` (first order) and `b` (Member) together trigger "Double points" (correct submission).  
- Other facts (`d`, `e`, `f`) are true but not required here, as the first condition (`a AND b`) was sufficient.  

**Unresolved Alternatives:**  
- It is unclear if other combinations (e.g., `b AND f` or `d AND e`) could also trigger "Double points" in other cases. This example only confirms the priority of `a AND b`.  
- The order channel (`c` = Website) is false here, but its role in other conditions remains untested.  

**Future Guidance:**  
Prioritize checking `a AND b` first for "Double points". If false, evaluate subsequent conditions using remaining facts.  
```
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If the customer is a first-time order (a), a member (b), and placed the order via the app (c), then "Double points" applies.  

**Observations:**  
- Trajectory H12 confirms that when a=TRUE, b=TRUE, and c=TRUE, the promotion is "Double points."  
- Other facts (d=TRUE, f=TRUE) are irrelevant here because the first condition (a AND b AND c) is evaluated first and triggers the promotion.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions (e.g., which facts are grouped) remains ambiguous. For example, "Double points" could also depend on fewer facts (e.g., a AND b), but this example supports the inclusion of c.  
- No evidence rules out other conditions (e.g., d and f) from being evaluated in future cases.  

**Instance-Specific Guidance:**  
Prioritize checking for a=TRUE, b=TRUE, and c=TRUE first, as they directly map to "Double points" in this case.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When the customer is a **Member** (fact b), the promotion **"Double points"** applies, regardless of other factors. This is supported by trajectory H13, where the submission of "No promotion" was incorrect despite the membership status being "Member."  

**Unresolved alternatives:**  
- The exact conditions for "Double points" (e.g., whether it requires additional facts like order day or channel) are not fully confirmed.  
- Other conditions (e.g., involving fact f: Saturday) might also apply but were not tested here.  

**Instance-specific guidance:**  
Prioritize fact **b (Member)** as a trigger for "Double points" unless contradicted by explicit conditions. If multiple conditions apply, use the first true one in the ordered list.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Future Cases

**Observations:**
- **e (store-brand item)** and **f (weekend order)** are true in this case.
- **a (first order)**, **b (member)**, **c (app)**, and **d (subtotal ≥ 200)** are false.

**Condition Mapping:**
- The three conditions must use all six facts once. Since **e** and **f** are true, one of the conditions must include them. The submitted label **"Double points"** was incorrect, implying the correct promotion is not tied to **e** and **f** alone.
- The **default** ("No promotion") is not triggered, as at least one condition is true.

**Unresolved Possibilities:**
- The promotion tied to **e** (store-brand item) and **f** (weekend) could be **"CNY 20 off"** or **"Free shipping"**. However, **"Double points"** was explicitly ruled out by feedback.
- The conditions for **"CNY 20 off"** or **"Free shipping"** likely involve **e** and **f** in combination with other facts (e.g., **d** or **c**), but these were not tested here.

**Instance-Specific Guidance:**
- Prioritize promotions linked to **e** (store-brand) and **f** (weekend) if they are true.
- Avoid assuming **"Double points"** applies unless **a** (first order) or **b** (member) is true.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the customer is a *Member* (fact **b**), the promotion is **"Free shipping"**, regardless of other factors. This is supported by observation **H15**, where the only true fact was **b**, and the submitted label **"Free shipping"** was confirmed correct.  

**Unresolved alternatives:**  
Other conditions (e.g., involving **d**, **e**, or **f**) are untested in this case but could override **b** if they were true. However, **b** is the only applicable fact here, so **"Free shipping"** is the correct choice.  

**Instance-specific guidance:**  
Prioritize **fact b** (Membership status = "Member") as the sole trigger for **"Free shipping"** when no other conditions are met.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When a customer has their first order (`a`), placed via the app (`c`), and includes a store-brand item (`e`), a promotion is applied. This combination of facts (`a AND c AND e`) likely triggers a promotion (e.g., "Double points" or "Free shipping"). The submission of "No promotion" was incorrect because these conditions are met, ruling out the default.  

**Unresolved Alternatives:**  
- The exact promotion (e.g., "Double points" vs. "Free shipping") is unclear.  
- The conditions may involve subsets of these facts (e.g., `a AND c` or `c AND e`), but the evidence confirms at least one condition is true.  

**Trajectory Support:**  
- Observation H16 confirms `a`, `c`, and `e` are true, invalidating "No promotion" as the correct label.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the customer's first order (a is true), the promotion is "CNY 20 off" regardless of membership status (b) or other factors. This is supported by trajectory H17, where a was true and the correct label was "CNY 20 off". Other possibilities (e.g., conditions involving d, e, or f) remain untested in this case.  

**Unresolved Alternatives:**  
- Could the promotion depend on a combination of a and another fact (e.g., a AND d)? Not ruled out here, as d was false in H17.  
- Could the default label ("No promotion") apply if a were false? Not tested in this case.  

**Instance-Specific Guidance:**  
Prioritize checking if a (first order) is true, as it directly maps to "CNY 20 off" in this instance. Verify if other conditions (e.g., d or e) are relevant in future cases where their facts are true.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the customer is a **Member** (b) **AND** the merchandise subtotal is at least CNY 200 (d), apply **"Free shipping"**. This is supported by trajectory H18, where these two facts were true, and the correct promotion was "Free shipping". Other conditions (e.g., involving store-brand items or order channel) are not tested here but may apply in different cases.  

**Unresolved Alternatives:**  
- Could "Free shipping" also apply under other conditions (e.g., store-brand items + weekend orders)?  
- Is "Member" status alone sufficient for another promotion if subtotal < CNY 200?  

**Instance-Specific Guidance:**  
Prioritize checking **b (Member)** and **d (subtotal ≥ 200)** first. If both are true, apply "Free shipping". Otherwise, evaluate remaining conditions.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the merchandise subtotal is ≥ CNY 200 (`d`), **Free shipping** applies. This overrides the default "No promotion" even if other conditions (e.g., weekend order `f`) are also true.  

**Observations from H19:**  
- `d` (CNY 218) is true, triggering **Free shipping**.  
- `f` (Saturday) is true but irrelevant if `d` is already met.  
- `e` (store-brand item) is false, ruling out promotions tied to store-brand items.  

**Unresolved Alternatives:**  
- The exact conditions for "Double points" or "CNY 20 off" are not confirmed here, but `d` alone is sufficient for **Free shipping**.  

**Instance-Specific Guidance:**  
Prioritize `d` (subtotal ≥ CNY 200) first, as it directly maps to **Free shipping**. Do not default to "No promotion" if `d` is met.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If the order is placed via the app **AND** the merchandise subtotal is ≥ CNY 200, apply **Free shipping**.  

**Observations:**  
- In observation **H20**, the order was placed via the app (`c = true`) and the subtotal was CNY 218 (`d = true`). The submitted label "Double points" was incorrect, confirming that the promotion triggered by `c AND d` is **Free shipping**, not "Double points".  
- This rules out the hypothesis that `a AND b` (first order + membership) triggers "Double points" in this instance.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether `c AND d` is checked before `a AND b`) remains unknown. However, the feedback confirms that `c AND d` takes precedence here.  
- Other combinations (e.g., `e OR f`) are not triggered in this case.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` (app + subtotal ≥ 200) before evaluating `a AND b` (first order + membership). If `c AND d` is true, apply **Free shipping**.
</trajectory_skill>