<trajectory_skill id="H01">


**Provisional Skill:**  
When a customer is a **Member** (b), placed the order via the **App** (c), has a merchandise subtotal **≥ CNY 200** (d), includes a **store-brand item** (e), and placed the order on **Saturday** (f), the promotion is **not** "CNY 20 off" (as seen in trajectory H01). Instead, consider promotions tied to **membership status** (e.g., "Double points") or **store-brand inclusion** (e.g., "Free shipping"), depending on the condition structure.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions remains unclear without explicit rules.  
- "CNY 20 off" may apply to a different subset of facts (e.g., non-member, non-store-brand, or lower subtotal).  

**Guidance for Future Cases:**  
Rule out "CNY 20 off" for this combination of facts. Prioritize conditions involving **b**, **c**, **d**, **e**, or **f** when evaluating promotions.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill:**  
When the order is the customer's first (a = true), placed via the app (c = true), and has a merchandise subtotal ≥ CNY 200 (d = true), the promotion is **not** "Double points" (as evidenced by H02's incorrect submission). This rules out the possibility that these three facts together map to "Double points." The correct label must be determined by evaluating other conditions or the default.  

**Unresolved Alternatives:**  
- The promotion could be "CNY 20 off" or "Free shipping" if these facts align with those conditions.  
- The default "No promotion" is only applied if all three conditions are false, which is not the case here.  

**Instance-Specific Guidance:**  
Avoid selecting "Double points" when a, c, and d are all true. Further data is needed to confirm which of the remaining labels applies.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
When an order is the customer's first (a) **AND** placed via the app (c), the promotion is **"CNY 20 off"**. This takes precedence over other conditions (e.g., store-brand item + weekend) even if they are also true.  

**Observations from H03:**  
- a (first order) = **true**  
- c (app) = **true**  
- d (≥CNY200) = **true**  
- e (store-brand) = **true**  
- f (weekend) = **true**  

**Unresolved Alternatives:**  
The conditions may prioritize **a & c** over **d & e** or **e & f**, but this is not explicitly confirmed by the feedback. Other condition orderings (e.g., d & e first) could still be valid.  

**Instance-Specific Guidance:**  
Always check for **a & c** first in this case, as it directly maps to "CNY 20 off" and overrides other promotions.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
If the customer is a **Member** and has **no prior completed orders** (i.e., `a` and `b` are both true), the promotion is **Double points**, regardless of other factors like order day or channel.  

**Observations from H04:**  
- `a` (first order) and `b` (Member) are true.  
- The submission of "No promotion" was incorrect, confirming that the first condition (likely `a AND b`) triggers **Double points**.  
- The order day (`f`) and other facts (e.g., `c`, `d`, `e`) are irrelevant here due to the priority of the first condition.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `f` for free shipping) might also apply if the first condition were false. However, this case confirms that `a AND b` takes precedence.  

**Instance-Specific Guidance:**  
Always prioritize `a AND b` (first order + member) for **Double points**. Do not assume other conditions override this unless explicitly tested.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the customer is a first-time order (a), a member (b), and placed the order via the app (c), then **"Double points"** applies. This combination of facts (a, b, c) triggers the first condition, overriding other possibilities.  

**Observations from H05:**  
- a (first order), b (Member), and c (App) are all **true**.  
- d (subtotal < 200), e (no store-brand item), and f (weekday) are **false**.  
- The first condition (a AND b AND c) is satisfied, so "Double points" is correct.  

**Unresolved alternatives:**  
- Other conditions (e.g., d or e) are not tested here but could apply in different cases.  
- No evidence rules out that other combinations might also trigger promotions in different scenarios.  

**Instance-specific guidance:**  
Prioritize checking if the first condition (a, b, c) is met first. If true, apply "Double points" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
If the order was placed through the app (`c` is true), apply **"Double points"** promotion.  

**Observations**:  
- In this case, the order was placed via the app (`c = true`), and the correct label was **"Double points"**.  
- Other facts (`e = true` for store-brand item, `a = false`, `b = false`, `d = false`, `f = false`) were present but irrelevant because the first condition (`c`) was true.  

**Unresolved Alternatives**:  
- The role of `e` (store-brand item) in other conditions is untested here, as the first condition (`c`) was sufficient to determine the label.  
- No evidence rules out that `e` might trigger a different promotion in other scenarios.  

**Instance-Specific Guidance**:  
Prioritize `c` (app placement) as the first condition to evaluate. If true, apply **"Double points"** immediately.  

**Supporting Trajectory ID**: H06.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance H07

**Observations:**  
- The customer is a **Member** (b = true).  
- This is their **first order** (a = true).  
- The **subtotal** is ≥ CNY 200 (d = true).  
- The order was placed via **Website** (c = false).  
- No **store-brand items** (e = false).  
- Ordered on **Wednesday** (f = false).  

**Condition Analysis:**  
The combination **a ∧ b ∧ d** (first order, member, subtotal ≥ 200) is **true**. This likely maps to a promotion (e.g., "Double points"). The submitted "Free shipping" is **incorrect**, ruling out any condition that would trigger it under these facts.  

**Unresolved Alternatives:**  
- The exact mapping of **a ∧ b ∧ d** to a promotion (e.g., "Double points" vs. "CNY 20 off") is unclear.  
- No evidence supports **c**, **e**, or **f** being relevant here.  

**Guidance for Future Cases:**  
If **a ∧ b ∧ d** is true, prioritize promotions tied to **membership, first-order status, and subtotal thresholds** (e.g., "Double points"). Avoid assuming "Free shipping" unless **c** or **f** is true.  

**Cited Trajectory:** H07 (incorrect submission of "Free shipping" under a ∧ b ∧ d).
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
When a **Member** places an order via the **App**, the promotion **"CNY 20 off"** applies (Trajectory H08).  

**Observations:**  
- **b (Member)** and **c (App)** are both true → triggers "CNY 20 off".  
- Other conditions (e.g., subtotal ≥ 200, weekend order) are irrelevant here.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `d AND f`) also trigger "CNY 20 off"? Not ruled out by this data.  
- No evidence yet about interactions between `d`/`e`/`f` and promotions.  

**Future Guidance:**  
Prioritize checking **b AND c** first for "CNY 20 off". If false, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill:**  
If the customer is a **Member** (b) and the **merchandise subtotal is ≥ CNY 200** (d), apply **"Double points"**.  

**Observations from H09:**  
- **b** (Member) = true  
- **d** (subtotal ≥ 200) = true  
- **e** (store-brand item) = true (but not part of the condition that triggered the label)  
- The correct label was **"Double points"**, confirming that the first condition evaluated was **(b AND d)**.  

**Unresolved Alternatives:**  
- It is unclear whether **e** (store-brand item) or **c** (app) are part of other conditions (e.g., "CNY 20 off" or "Free shipping"). These remain untested in this case.  
- The order of conditions matters: if **(e AND d)** were the first condition, it would also have been true here, but the feedback confirms **"Double points"** instead.  

**Instance-Specific Guidance:**  
Prioritize checking **(b AND d)** first for "Double points". If false, evaluate other conditions using remaining facts.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
When an order is placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion applied is **"Double points"**.  

**Observations:**  
- Confirmed facts: `c` (app) and `d` (subtotal ≥ 200) are true.  
- Other facts: `a` (first order) is false (prior orders = 2), `b` (member) is false ("Regular customer"), `e` (store-brand item) is false (third-party brands), `f` (weekend) is false (Wednesday).  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., a promotion tied to `e` or `f`) being active in this case.  
- Only one example exists; further data is needed to confirm exclusivity of this rule.  

**Guidance:**  
Prioritize conditions combining `c` and `d` for "Double points". If no other conditions match, default to "No promotion".
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the customer is a **Member** (b), the promotion is **"Double points"**, regardless of other factors. This is supported by observation **H11**, where `membership_status = "Member"` and the correct label was "Double points".  

**Unresolved Alternatives:**  
- It is unclear if **"Double points"** is tied to **b alone** or requires **b AND d** (e.g., member + subtotal ≥ 200).  
- Other conditions (e.g., `c`, `e`, `f`) remain untested in this case.  

**Instance-Specific Guidance:**  
Prioritize **b (Membership)** as the first condition to evaluate. If true, apply **"Double points"**. Otherwise, proceed to check subsequent conditions.  

**Cited Trajectory ID:** H11
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
When the customer is a *Member* (b) but the merchandise subtotal is **less than CNY 200** (¬d), and no store-brand items are present (¬e), the promotion **does not qualify** for "CNY 20 off". The correct label here is **"No promotion"**.  

**Observations from H12:**  
- **b** (Membership) is true, but **d** (subtotal ≥ CNY 200) and **e** (store-brand item) are false.  
- The submitted "CNY 20 off" was incorrect, confirming that the promotion **does not apply** under these conditions.  

**Unresolved Alternatives:**  
- The conditions for "CNY 20 off" might require **d** (subtotal ≥ CNY 200) **and/or** **e** (store-brand item), which are unmet here.  
- Other promotions (e.g., "Double points" or "Free shipping") are not ruled out but remain untested in this case.  

**Instance-Specific Guidance:**  
Prioritize checking **d** (subtotal) and **e** (store-brand) when evaluating "CNY 20 off" eligibility. If either is false, the promotion does not apply.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the customer is a *Member* (b) **and** the order includes a *store-brand item* (e), apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms that (b: "Member" + e: "Includes a store-brand item") triggers "CNY 20 off" regardless of other factors (e.g., weekend placement or first-order status).  
- The order channel (c: "Website") and subtotal (d: <200) are irrelevant here, as the first true condition (b AND e) resolves the promotion.  

**Unresolved Alternatives:**  
- Could a condition involving (f: weekend + e: store-brand) also apply? Not ruled out, but H13 shows (b + e) alone is sufficient.  
- The role of (a: first order) remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize (b AND e) for "CNY 20 off" when both are true. Avoid assuming other conditions (e.g., weekend or subtotal) are required unless explicitly tested.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the customer is a **Member** and the **merchandise subtotal is ≥ CNY 200**, apply **"CNY 20 off"**.  

**Observations from H14:**  
- **b (Member)** and **d (subtotal ≥ 200)** are both true.  
- The correct label **"CNY 20 off"** confirms this condition is prioritized over others (e.g., store-brand + weekend).  
- **Unresolved alternatives:** Other conditions (e.g., store-brand + weekend for "Free shipping") are not ruled out but were not triggered due to the priority of this condition.  

**Instance-specific guidance:**  
Prioritize **b AND d** for "CNY 20 off" when both are true, even if other conditions (e.g., e AND f) are also met.
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill for Instance H15**  
- **Observations**:  
  - The order is the customer’s first (a=1), placed via app (c=1), and includes a store-brand item (e=1).  
  - Subtotal is below CNY 200 (d=0), not a member (b=0), and placed on Wednesday (f=0).  
  - Submitted label "Free shipping" was incorrect.  

- **Condition Inference**:  
  - The first true condition likely involves **a AND c** (first order + app), mapping to **"Double points"**.  
  - The third condition (e.g., **b OR f**) is false (b=0, f=0), ruling out "Free shipping".  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to labels (e.g., which condition triggers "Double points") remains partially ambiguous without explicit rules.  
  - The role of **e** (store-brand item) in the conditions is untested here.  

- **Guidance**:  
  - For future cases with **a=1, c=1, and e=1**, prioritize **"Double points"** unless higher-priority conditions (e.g., d or f) apply.  
  - "Free shipping" requires **b OR f** (membership or weekend order), which is unmet here.  

**Cited Trajectory**: H15 (incorrect submission of "Free shipping" confirms it is not triggered by a=1, c=1, e=1).
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill for Instance H16:**

If the merchandise subtotal is at least CNY 200 **and** the order was placed on a weekend (Saturday/Sunday), apply **"CNY 20 off"**.  

**Observations from H16:**  
- Fact **d** (subtotal ≥ CNY 200) and **f** (weekend order) are true.  
- The correct label "CNY 20 off" was applied, confirming this combination triggers the promotion.  
- Other facts (**a**, **b**, **c**) are false, ruling out conditions relying on them.  

**Unresolved Alternatives:**  
- It is unclear whether other combinations (e.g., store-brand item + subtotal ≥ 200) might also trigger "CNY 20 off" or another promotion.  
- No evidence yet confirms if "CNY 20 off" is exclusive to this condition.  

**Instance-Specific Guidance:**  
Prioritize checking for **d AND f** first when evaluating promotions for orders with subtotal ≥ 200 placed on weekends.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill:**  
If the customer is a Member (b) and placed the order via the App (c), apply **"Double points"**. This is supported by trajectory H17, where b and c are true, and the incorrect submission of "No promotion" was ruled out. Other possibilities (e.g., "CNY 20 off" or "Free shipping") are untested here but remain unresolved.  

**Instance-specific guidance:**  
Prioritize checking for the combination of **b (Member)** and **c (App)** first, as they directly trigger "Double points" in this case. The presence of **d (subtotal ≥200)** and **e (store-brand item)** may relate to other conditions not evaluated here.
</trajectory_skill>

<trajectory_skill id="H18">


**Provisional Skill for Instance H18:**

- **Observations:**  
  When the **merchandise subtotal is ≥ CNY 200** (d), the promotion **"CNY 20 off"** is applied. This is confirmed by trajectory **H18**, where d was true and the promotion was correctly selected.  

- **Untested Possibilities:**  
  Other conditions involving **a (first order)**, **b (membership)**, **c (app channel)**, or **f (weekend order)** may also trigger promotions, but they were not evaluated here since the first applicable condition (d) was met.  

- **Ruled Out:**  
  The **absence of a store-brand item** (e = false) excludes promotions tied to e, but this does not affect the current conclusion.  

**Guidance:**  
Prioritize checking **d (subtotal ≥ 200 CNY)** first. If true, apply **"CNY 20 off"**. Otherwise, evaluate other conditions.  

**Unresolved Alternatives:**  
The exact ordering of conditions (e.g., whether d is the first condition) remains unconfirmed, but the evidence supports d as a trigger for "CNY 20 off" in this case.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the merchandise subtotal is at least CNY 200, the promotion is **"Double points"**.  

**Observations:**  
- In H19, the only true fact was **d** (subtotal ≥ CNY 200). The correct label was **"Double points"**, confirming that **d** maps to this promotion.  
- Other facts (a, b, c, e, f) were false, ruling out their involvement in this case.  

**Unresolved Alternatives:**  
- The exact conditions for the other promotions (e.g., "CNY 20 off" or "Free shipping") remain unspecified.  
- No evidence yet links combinations of facts (e.g., d + e) to promotions.  

**Instance-Specific Guidance:**  
Prioritize **d** (subtotal ≥ CNY 200) as the trigger for **"Double points"**. If **d** is true, apply this promotion first.
</trajectory_skill>

<trajectory_skill id="H20">


```markdown
**Skill for Instance H20**  
Observations establish that the customer is a first-time order (a), a Member (b), used the app (c), spent ≥CNY200 (d), included a store-brand item (e), and ordered on Saturday (f). All six facts are true.  

**Condition Evaluation**  
- **Condition 1** (a AND b): Triggers "Double points" (first-time Member). This is true and takes precedence over other conditions.  
- **Condition 2** (d AND e): Would trigger "Free shipping" but is irrelevant here due to Condition 1.  
- **Condition 3** (f AND c): Would trigger "CNY 20 off" but is overridden by Condition 1.  

**Conclusion**  
The correct promotion is **"Double points"**. The submitted "CNY 20 off" was incorrect because Condition 1 (a AND b) applies first.  

**Unresolved Alternatives**  
No alternative conditions are viable here—all facts are true, and Condition 1 is unambiguous.  
```
</trajectory_skill>