<trajectory_skill id="H01">


**Provisional Skill for Instance H01:**

If the customer is a first-time orderer (a), a Member (b), and placed the order via the App (c), then **"CNY 20 off"** applies.  
- **Supporting Trajectory ID:** H01  
- **Evidence:** All three facts (a, b, c) are true in this case, and the correct label was "CNY 20 off".  
- **Unresolved Alternatives:** Other conditions (e.g., involving fact d, e, or f) are untested here but could override this rule in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking the combination of a (first order), b (Member), and c (App) first. If all are true, apply "CNY 20 off". If not, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02**  
Observations establish that only fact **d** (subtotal ≥ CNY 200) is true. The submitted label "No promotion" is incorrect, so one of the three conditions must apply. Since **d** is true, the promotion likely depends on this fact. Possible untested conditions:  
- **Condition 1**: `d` → "Free shipping" (common for subtotal thresholds).  
- **Condition 2**: `d AND e` → "CNY 20 off" (but **e** is false here).  
- **Condition 3**: `c OR f` → "Double points" (but **c** and **f** are false).  

**Evidence rules out** conditions requiring **e**, **c**, or **f**. The most plausible active condition is **d** alone, mapping to "Free shipping".  

**Guidance**: For future cases, if **d** is true and no other facts are met, prioritize "Free shipping" over "No promotion". Unresolved alternatives: Could **d** trigger "CNY 20 off" instead? (Trajectory H02 does not clarify.)  

**Provisional Skill**:  
If the merchandise subtotal is ≥ CNY 200 and no other conditions apply, apply "Free shipping".
</trajectory_skill>

<trajectory_skill id="H03">


**Skill:**  
For orders with `prior_completed_orders = 0` (a), `membership_status = "Member"` (b), and `product_brands = "Includes a store-brand item"` (e), but **order_channel = "Website"** (¬c) and **merchandise_subtotal_cny_before_discounts_excluding_shipping < 200** (¬d), the promotion **"Double points"** is **not applicable**. The correct label depends on whether the conditions requiring `c` (app placement) or `d` (subtotal ≥200) are met. Trajectory H03 confirms that **"Double points"** is invalid here due to ¬c and ¬d.  

**Unresolved alternatives:**  
- Could a condition like `(a AND b AND f)` (first order, member, weekend) trigger "Double points"?  
- Could `(e AND f)` (store-brand item + weekend) trigger a different promotion?  

**Instance-specific guidance:**  
Prioritize conditions involving `c` (app) or `d` (subtotal ≥200) first. If unmet, check for combinations of `a`, `b`, `e`, `f` in order. If all fail, default to "No promotion".
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
- **Observations**:  
  - `a` (first order), `e` (store-brand item), and `f` (weekend order) are all **true**.  
  - These facts triggered the **"CNY 20 off"** promotion.  
  - Other conditions (e.g., `d`, `c`, `b`) are **false** in this case.  

- **Supported Rule**:  
  If `a AND e AND f` are true, the promotion is **"CNY 20 off"**.  

- **Unresolved Alternatives**:  
  - The exact structure of the three conditions (e.g., whether `a`, `e`, and `f` are grouped in one condition) is inferred from this single example.  
  - Other combinations (e.g., `d AND c` for free shipping) remain untested here.  

- **Instance-Specific Guidance**:  
  For future cases, prioritize checking if `a`, `e`, and `f` are all true first, as this maps to **"CNY 20 off"** in this instance.
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill for Instance H05**  
If the customer is not a first-time order (a = false), is not a "Member" (b = false), and does not meet any of the following:  
- **Condition 1:** First-time order (a = true)  
- **Condition 2:** Member + store-brand item (b = true AND e = true)  
- **Condition 3:** App + subtotal ≥ CNY200 + weekend order (c = true AND d = true AND f = true),  
then **"No promotion"** applies by default.  

**Observations from H05:**  
- a = false (prior orders = 2), b = false ("Regular customer"), c = true, d = true, e = true, f = false (Wednesday).  
- None of the three conditions (a, b∧e, c∧d∧f) are true, so the default "No promotion" is correct.  

**Unresolved Alternatives:**  
- Other promotions (e.g., "CNY 20 off" or "Free shipping") may apply if different conditions (e.g., c∧d without f) are used, but this case does not test those.  
- The exact mapping of conditions to promotions (e.g., which condition corresponds to which label) remains unspecified.  

**Instance-Specific Guidance:**  
Focus on the three conditions:  
1. First-time order (a).  
2. Member + store-brand item (b∧e).  
3. App + subtotal ≥ CNY200 + weekend (c∧d∧f).  
If none are met, apply "No promotion."
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the order is the customer's first (a), placed via the app (c), and has a merchandise subtotal ≥ CNY 200 (d), apply **"CNY 20 off"**.  

**Observations from H06:**  
- a (first order), c (app), and d (subtotal ≥ 200) are all true.  
- These facts align with the submitted label **"CNY 20 off"**, confirmed correct.  
- Other facts (e.g., e and f) are unused in this condition, per the task structure.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., e + f → "Free shipping") being valid in other cases.  
- The exact structure of the three conditions is inferred but not explicitly confirmed.  

**Future Guidance:**  
Prioritize checking for **a + c + d** first. If true, apply **"CNY 20 off"**. Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
When all six facts (a–f) are false, the default promotion "No promotion" applies. The submitted label "CNY 20 off" was incorrect because none of the conditions (which require combinations of facts) were met.  

**Observations**  
- All six facts (a–f) are false in this case.  
- The conditions for promotions (e.g., "CNY 20 off") likely depend on at least one fact being true (e.g., `f` for weekend orders or `d` for subtotal ≥ CNY 200).  
- Since no facts are true, the default "No promotion" is the only valid label.  

**Unresolved Alternatives**  
- The exact structure of the three conditions is unknown, but they must each require at least one fact to be true.  
- If future cases involve partial fact truth, the conditions must be evaluated in order.  

**Instance-Specific Guidance**  
Always check if any facts are true before selecting a promotion. If all facts are false, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
For orders placed on weekends (Saturday/Sunday) with a merchandise subtotal ≥ CNY 200 (`f AND d`), apply **"CNY 20 off"**. This overrides other promotions like "Double points" (which may require membership or first-time status, both false here). The presence of a store-brand item (`e`) and app placement (`c`) are unused in this case but are likely tied to other conditions.  

**Unresolved alternatives:**  
- The exact conditions for "Free shipping" or "Double points" remain ambiguous without further examples.  
- The role of `e` (store-brand item) and `c` (app) in other conditions is untested.  

**Instance-specific guidance:**  
Prioritize `f AND d` for "CNY 20 off" when applicable. Avoid assuming "Double points" applies without verifying membership (`b`) or first-time status (`a`).
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill for Instance H09:**

- **Observations:**  
  - When `b` (Membership: "Member") and `c` (Order via App) are both true, the promotion "CNY 20 off" applies.  
  - This is confirmed by trajectory H09, where these two facts were true, and the correct label was "CNY 20 off".  

- **Untested Possibilities:**  
  - Whether other combinations (e.g., `f` with `d` or `e`) could also trigger "CNY 20 off" or other promotions.  

- **Rule Out:**  
  - The promotion "Free shipping" or "Double points" is not triggered by `b` and `c` alone in this case.  

**Guidance for Future Cases:**  
If a customer is a member (`b`) and placed the order via the app (`c`), apply "CNY 20 off" unless a higher-priority condition is met.  

**Unresolved Alternatives:**  
Other conditions (e.g., involving `f` or `d`) may also apply depending on the order of evaluation.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10:**

- **Observations:**  
  - The order was placed on **Saturday** (fact **f** is true).  
  - The **merchandise subtotal** is **CNY 86** (fact **d** is false).  
  - The customer is a **Member** (fact **b** is true) but used the **Website** (fact **c** is false).  
  - No **store-brand items** (fact **e** is false).  

- **Condition Analysis:**  
  - **Condition 1** (e.g., `a AND e`): Fails because **e** is false.  
  - **Condition 2** (e.g., `b AND c AND d`): Fails because **c** and **d** are false.  
  - **Condition 3** (e.g., `f AND d`): Fails because **d** is false.  
  - **Default:** "No promotion" applies when all conditions fail.  

- **Conclusion:**  
  The submission of "Free shipping" was incorrect because the subtotal (**d**) did not meet the threshold. The correct promotion is **"No promotion"**.  

**Instance-Specific Guidance:**  
- When **f** is true (weekend order) but **d** is false (subtotal < CNY 200), and no other conditions apply, the default is **"No promotion"**.  
- **Unresolved Alternatives:** Other conditions (e.g., involving **b** or **a**) may apply in different scenarios but are not triggered here.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When a customer is a **Member** (b) and places their **first order** (a), they qualify for **Double points**. This combination of facts (a AND b) triggers the "Double points" promotion. Other conditions (e.g., subtotal ≥ CNY 200, weekend orders, store-brand items) may apply to different promotions but were not relevant in this case.  

**Instance-Specific Guidance:**  
- **Tested:** a (first order) + b (Member) → "Double points" (confirmed correct via H11).  
- **Untested Alternatives:** Other promotions (e.g., CNY 20 off, Free shipping) might apply if different fact combinations are met, but no evidence rules them out here.  
- **Unresolved:** The exact structure of the three ordered conditions is unclear, but a AND b is a strong candidate for the first condition.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12**  
If the customer is a first-time orderer (a), a member (b), and placed the order via the app (c), then **"Double points"** applies.  

**Evidence**:  
- Trajectory H12 confirms this combination (a, b, c) triggers "Double points" (correct submission).  
- Other conditions (d, e, f) are irrelevant here because the first condition is true.  

**Unresolved Alternatives**:  
- It is unclear whether other combinations (e.g., d + e, or f alone) might also map to "Double points" in other cases.  
- The exact mapping of facts to conditions (e.g., which facts are grouped in the three ordered conditions) remains partially unknown.  

**Guidance**:  
Prioritize checking for the (a AND b AND c) condition first. If true, apply "Double points" without evaluating other conditions.
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill:**  
If the customer is a **Member** (b) **and** the order was placed on a **Saturday/Sunday** (f), then a promotion applies (e.g., "Double points"). This overrides the default "No promotion" in such cases.  

**Observations from H13:**  
- **b (Member)** and **f (Saturday)** are true, but the submitted "No promotion" was incorrect.  
- **Unresolved alternatives:** The exact promotion (e.g., "Double points" vs. "CNY 20 off") depends on the condition's mapping, which is not fully specified here.  
- **Evidence rules out:** Conditions relying on false facts (e.g., app channel [c], subtotal ≥200 [d], store-brand item [e]).  

**Future Guidance:**  
Check for **b AND f** first. If true, apply the associated promotion (not "No promotion").
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14**  
When an order includes a store-brand item (e) and was placed on a weekend (f), but has a merchandise subtotal < CNY 200 (¬d), is placed via Website (¬c), and the customer is a "Regular customer" (¬b), the promotion is **not** "Double points" (as submitted).  

**Observations:**  
- e (store-brand) and f (weekend) are true, but other facts (¬a, ¬b, ¬c, ¬d) rule out most conditions.  
- The submitted "Double points" was incorrect, implying that the promotion here is either the default or another option (e.g., "No promotion").  

**Unresolved Alternatives:**  
- The three conditions may involve combinations like (e AND f) → "CNY 20 off" or (e OR f) → "Free shipping", but this remains untested.  
- The default promotion (e.g., "No promotion") may apply when none of the three conditions are met.  

**Guidance:**  
For future cases with e and f true but ¬d, ¬c, ¬b, prioritize the default unless explicit conditions involving e/f are confirmed.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill Induction (H15):**  
- **Observation:** The correct promotion was "Free shipping" when the customer was a **Member** (b = true), but no other facts (a, c, d, e, f) were true.  
- **Inference:** The first condition likely checks **b (Member)** alone, mapping to **"Free shipping"**. Other conditions use remaining facts (e.g., d + e for "CNY 20 off", a + f for "Double points").  
- **Unresolved Alternatives:** While this aligns with H15, other scenarios (e.g., a non-member with d and e) could trigger different promotions. No evidence rules out alternative condition mappings yet.  

**Instance-Specific Guidance:**  
- If **b (Member)** is true and no higher-priority condition applies, **"Free shipping"** is the default promotion.  
- Verify that all six facts are uniquely assigned across conditions in future cases.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When the customer's first order (a), placed via the app (c), and includes a store-brand item (e), the promotion is **"CNY 20 off"**.  

**Observations:**  
- Trajectory H16 confirms that conditions a, c, and e are true.  
- The submitted "No promotion" was incorrect, ruling out the default.  
- The promotion "CNY 20 off" is triggered by a combination of a (first order) and c (app), possibly with e (store-brand item) as a secondary factor.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unclear, but this skill is provisional based on the feedback.  
- Other promotions (e.g., "Double points" or "Free shipping") may apply under different combinations of facts not tested here.  

**Instance-Specific Guidance:**  
For future cases where a, c, and e are true, prioritize **"CNY 20 off"** unless contradicted by explicit condition rules.
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill for Instance H17**  
- **Observations**:  
  - The customer has no prior orders (a = true), but membership status is "Regular customer" (b = false), order was placed via Website (c = false), merchandise subtotal is CNY 86 (d = false), products are third-party (e = false), and order was on Wednesday (f = false).  
  - The submitted label "CNY 20 off" was correct, indicating the default promotion applies when all three conditions are false.  

- **Established Rule**:  
  If **none of the three conditions** (built from the six facts) are met, the **default promotion is "CNY 20 off"**.  

- **Unresolved Alternatives**:  
  - The exact definitions of the three conditions are unknown. For example, the conditions might involve combinations like (a AND b), (c AND d), (e OR f), but this is speculative.  
  - Other promotions (e.g., "Double points," "Free shipping") could apply under different condition configurations not tested here.  

- **Instance-Specific Guidance**:  
  Prioritize checking if any of the three conditions (likely involving a, b, c, d, e, f) are met. If all are false, default to "CNY 20 off."  

**Caveat**: This rule is provisional and based solely on H17. Further data is needed to confirm condition definitions.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
If the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"**.  

**Observations:**  
- Trajectory H18 confirms this rule: `d` (subtotal ≥200) and `e` (store-brand item) are true, triggering "Free shipping."  
- Other facts (`a`, `c`, `f`) are false here, so they do not interfere.  

**Unresolved Alternatives:**  
- It is unclear whether `d` and `e` alone are sufficient for "Free shipping" or if additional conditions (e.g., `b` for members) might also apply. This requires further data to confirm.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `d` and `e` for "Free shipping" unless contradicted by other rules.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the customer is a **Member** (b), placed the order via **App** (c), and has a **subtotal ≥ CNY 200** (d), then **"CNY 20 off"** applies. This is supported by trajectory H19, where all three facts (b, c, d) are true, and the incorrect submission of "No promotion" was ruled out. The order day (Saturday, f) and absence of store-brand items (e) are irrelevant here. Unresolved: Whether the promotion prioritizes "CNY 20 off" over "Free shipping" (if both conditions are met).  

**Instance-specific guidance:**  
Check for combinations of **b, c, d** to trigger **"CNY 20 off"**. Avoid assuming "No promotion" when **b, c, d** are true.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
For this instance, the promotion is determined by the first met condition among:  
1. **a AND d** → "Free shipping" (applies if first order and subtotal ≥200 CNY).  
2. **b AND c** → "Double points" (applies if member and app-order).  
3. **e AND f** → "CNY 20 off" (applies if store-brand item and weekend order).  

**Observations:**  
- The order qualifies for **condition 1** (a: first order, d: subtotal ≥200 CNY).  
- This rules out "Double points" (condition 2) and "CNY 20 off" (condition 3).  
- **Trajectory ID H20** confirms "Free shipping" is the correct label, not "Double points".  

**Unresolved Alternatives:**  
- No evidence contradicts the condition order or fact mappings.  
- Future cases must prioritize condition 1 (a AND d) if applicable.
</trajectory_skill>