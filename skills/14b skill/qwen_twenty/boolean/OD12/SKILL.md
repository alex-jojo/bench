<trajectory_skill id="H01">


**Skill for Future Cases**  
When the order is the customer's first (a), the subtotal is ≥ CNY 200 (d), and the order includes no store-brand items (¬e), the applicable promotion is **"CNY 20 off"** (Condition 1: a AND d). The presence of membership (b) and app placement (c) does not override this, as they map to other conditions. The absence of a store-brand item (¬e) rules out "Free shipping" (which would require e), and the order day (¬f) is irrelevant here.  

**Unresolved Alternative**: If Condition 1 were not triggered (e.g., if d were false), the next condition (b AND c) would apply, leading to "Double points." This remains untested in this case.  

**Supporting Trajectory**: H01 (incorrect submission of "Free shipping" confirms e is false, and a/d are true).
</trajectory_skill>

<trajectory_skill id="H02">


**Skill for Instance H02:**  
If the customer is a **Member** and placed the order via the **App**, apply **"CNY 20 off"**.  

**Observations:**  
- **Trajectory H02** confirms that when `membership_status = "Member"` and `order_channel = "App"` (facts **b** and **c**), the promotion is **"CNY 20 off"**.  
- Other facts (e.g., `prior_completed_orders = 0` (a), `merchandise_subtotal < 200` (d), etc.) are irrelevant here because the first applicable condition (b ∧ c) takes precedence.  

**Unresolved Alternatives:**  
- The order of conditions is critical. If **a** (first order) were checked before **b ∧ c**, the promotion might have been **"Double points"** instead. However, **H02** rules this out by confirming **"CNY 20 off"** as correct.  
- No evidence yet links **a** (first order) to **"Double points"** or other promotions.  

**Future Guidance:**  
Prioritize checking **b ∧ c** (Member + App) first for **"CNY 20 off"**, unless overridden by higher-priority conditions.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
When a customer is a **Member** (b) and placed the order via the **App** (c), the promotion applied is **Double points**. This overrides other conditions (e.g., subtotal ≥ CNY 200 and store-brand item) because the first true condition (b AND c) takes precedence.  

**Key Observations**  
- **Trajectory H03** confirms: b (Member) and c (App) are true → **Double points** is the correct label, not "Free shipping" (default).  
- **Unresolved Alternatives**: The structure of the three ordered conditions is not fully known, but the evidence rules out "Free shipping" as the default in this case.  

**Future Guidance**  
Prioritize checking if **b AND c** are true first; if so, apply **Double points**. Only default to "Free shipping" if none of the three conditions are met.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
When a customer has their first order (a) and the merchandise subtotal is at least CNY 200 (d), the promotion "CNY 20 off" applies. This is supported by trajectory H04, where `prior_completed_orders = 0` (a = true) and `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d = true). Other facts (e.g., membership status, order channel) are not required for this condition.  

**Unresolved Alternatives:**  
- It is unclear whether membership status (b) or other facts (c, e, f) are used in other conditions.  
- The exact structure of the three conditions remains partially unknown, as only one condition (a AND d) has been confirmed here.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
If the customer is a "Member" and placed the order via the app (facts **b** and **c**), the promotion "CNY 20 off" applies, regardless of other conditions. This combination overrides lower-priority conditions.  

**Observations:**  
- **b** (Member) and **c** (App) are both true.  
- The submitted "No promotion" was incorrect because the combination of **b** and **c** triggers "CNY 20 off" (Condition 2).  
- Other facts (**e**, **f**) are true but irrelevant here, as the first matching condition takes precedence.  

**Unresolved Alternatives:**  
- The exact structure of the three ordered conditions is unclear, but **b** and **c** together likely form a high-priority rule.  
- Other promotions (e.g., "Free shipping" for **d** or "Double points" for **a**) are not triggered here.  

**Instance-Specific Guidance:**  
Prioritize checking **b** (Membership) and **c** (App) first. If both are true, apply "CNY 20 off" immediately.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Induction (Instance H06):**  
- **Observations:** The customer has a first order (a: true), used the app (c: true), and met the subtotal threshold (d: true). The submission of "CNY 20 off" was incorrect.  
- **Condition Logic:** The first true condition in the evaluation order must map to "Double points" (not "CNY 20 off"). This implies that **Condition 1** likely uses **a AND c** (first order + app) to trigger "Double points", overriding the subtotal-based "CNY 20 off" (Condition 2).  
- **Unresolved Alternatives:** The exact structure of Conditions 1–3 is unclear, but the evidence rules out "CNY 20 off" as the correct label here. Future cases with a: true, c: true, and d: true should prioritize "Double points" unless higher-priority conditions (e.g., e AND f) are met.  
- **Supporting Trajectory ID:** H06 (submission: "CNY 20 off" was incorrect).  

**Guidance:** When a: true and c: true, prioritize "Double points" over "CNY 20 off" unless a higher-priority condition (e.g., e AND f) applies.
</trajectory_skill>

<trajectory_skill id="H07">


**Provisional Skill for Instance H07**  
If the customer is a **Member** (b = true) and the order is **not** their first order (a = false), then **"CNY 20 off"** applies, assuming no higher-priority condition is met.  

**Observations:**  
- **b = true** (Membership status is "Member") directly triggered the "CNY 20 off" promotion in this case.  
- Other facts (a = false, c = false, d = false, e = false, f = false) were not sufficient to activate other conditions.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully determined. For example, it is unclear whether "CNY 20 off" depends on **b alone** or **b OR c** (as in this case, c = false).  
- The role of **d, e, f** in the conditions remains unspecified, as they were all false here.  

**Instance-Specific Guidance:**  
- Prioritize checking **b (Membership)** when evaluating promotions.  
- If **b = true** and **a = false**, "CNY 20 off" is likely the correct label unless another condition (e.g., involving **d, e, f**) overrides it.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the customer is a "Member" and the order includes a store-brand item, the promotion is **"Double points"**. This overrides other conditions. The order in H08 met this condition (facts **b** and **e**), making **"Double points"** the correct promotion, not **"Free shipping"**. The feedback invalidates the submission of **"Free shipping"** for this case.  

**Unresolved Alternatives:**  
- The structure of the three conditions is not fully determined, but **b AND e** likely maps to **"Double points"**.  
- Other conditions (e.g., **d AND f** or **f alone**) may map to **"Free shipping"** or **"CNY 20 off"**, but they were not triggered here.  

**Instance-Specific Guidance:**  
For future cases, prioritize checking **membership status** and **store-brand items** first, as they directly trigger **"Double points"**. If **"Free shipping"** is submitted, verify whether the order channel (**c**) or other conditions override it.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill for Instance H09**  
When a customer is a *Member* (fact b) **and** the order was placed on a *Saturday/Sunday* (fact f), a promotion applies. This overrides the default "No promotion" label. The submitted "No promotion" was incorrect because both **b** and **f** are true, satisfying a condition that maps to one of the active promotions ("Double points", "CNY 20 off", or "Free shipping").  

**Unresolved Alternative**: The exact promotion (e.g., which of the three active options) cannot be determined from this observation alone, as the mapping of conditions to labels is not fully specified. However, the presence of **b** and **f** confirms a promotion is active.  

**Supporting Trajectory ID**: H09.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
When the customer's first order (a) and merchandise subtotal ≥ CNY 200 (d), the promotion is **"Double points"**, not "CNY 20 off". This observation rules out the assumption that "CNY 20 off" applies to this condition. The correct label for H10 is **"Double points"**, as the first true condition (a AND d) maps to this label.  

**Unresolved Alternatives:**  
Other condition-label mappings (e.g., e AND f → "Free shipping") remain possible but are not confirmed by this observation.  

**Instance-Specific Guidance:**  
Prioritize checking if the first true condition (a AND d) triggers "Double points" instead of "CNY 20 off".
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the customer is a **Member** (b), placed the order via the **App** (c), and the order was on a **Saturday/Sunday** (f), then apply **"CNY 20 off"**.  

**Observations:**  
- This instance confirms that **b AND c AND f** triggers **"CNY 20 off"** (trajectory H11).  
- The subtotal (CNY 86) and third-party brands (e false) are irrelevant here, as they do not conflict with this rule.  

**Unresolved Alternatives:**  
- Other combinations (e.g., **d AND e** for "Free shipping" or **a AND d** for "Double points") remain untested in this instance.  
- No evidence rules out overlapping conditions (e.g., **b AND d** for "Double points") in other scenarios.  

**Instance-Specific Guidance:**  
Prioritize **b AND c AND f** for "CNY 20 off" when all three facts are true.
</trajectory_skill>

<trajectory_skill id="H12">


**Provisional Skill for Instance H12**  
If the order is the customer's first (a = true), includes a store-brand item (e = true), but the subtotal is below CNY 200 (d = false), the order was placed via Website (c = false), and not on weekend (f = false), then **no promotion applies**.  

**Observations:**  
- Trajectory H12 confirms that the default "No promotion" is triggered when none of the three conditions are met.  
- The presence of a store-brand item (e) and first-order status (a) does not override other conditions (e.g., d, c, f) that fail to meet thresholds.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unknown, but they likely exclude combinations like (a AND d), (e AND f), or (b OR c), all of which are false here.  
- No evidence rules out that a different condition structure (e.g., e alone) might have triggered a promotion in other cases.  

**Future Guidance:**  
Check for conditions that require **both** a and d (e.g., "First order with subtotal ≥ CNY 200") or **either** e or f (e.g., "Store-brand item or weekend order"). If none apply, default to "No promotion."
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
# Provisional Skill for Promotion Selection

**Observations from H13:**
- The customer is a **Member** (b = true).
- The submitted label **"CNY 20 off"** was correct.
- The first true condition evaluated must have been **b** (membership status), as other conditions (e.g., a, f) did not override it.

**Rule Established:**
- If **b (member)** is true, the promotion **"CNY 20 off"** is applied **before** other conditions (e.g., first order, weekend, etc.).

**Unresolved Alternatives:**
- The order of conditions is critical. If **b** were not the first condition, the result might differ.
- The exact structure of the three conditions is unknown, but **b** appears to be a high-priority trigger for "CNY 20 off".

**Instance-Specific Guidance:**
- For future cases, prioritize **b (member)** as the first condition to evaluate. If true, apply **"CNY 20 off"** immediately.
- If **b** is false, proceed to evaluate subsequent conditions (e.g., a, d, f, etc.) in order.
```
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14:**  
If the order includes a store-brand item (e), a promotion applies. The incorrect submission of "No promotion" was ruled out because the presence of a store-brand item (e = true) satisfies a condition that triggers a non-default promotion.  

**Unresolved Alternatives:**  
- The specific promotion linked to e (e.g., "CNY 20 off" or "Free shipping") remains uncertain without explicit condition-to-label mapping.  
- Other conditions (e.g., a + b or d + e) may also apply, but e is confirmed to be true here.  

**Instance-Specific Guidance:**  
Prioritize promotions tied to e (store-brand item) when true, regardless of other factors. Avoid defaulting to "No promotion" if e is met.
</trajectory_skill>

<trajectory_skill id="H15">


**Provisional Skill (Instance-Specific Guidance):**  
If the order is placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d), then "Free shipping" applies.  

**Evidence from H15:**  
- `order_channel` = "App" → **c is true**.  
- `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 → **d is true**.  
- Other facts (a, b, e, f) are false, ruling out other conditions.  

**Unresolved Alternatives:**  
- No evidence confirms whether other combinations (e.g., `e AND f` for "CNY 20 off") are valid in this instance.  
- The default "No promotion" remains untested here.  

**Future Cases:**  
Prioritize checking `c AND d` first for "Free shipping." If false, evaluate other conditions sequentially.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16**  
When a customer is a **Member** (b) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion **"CNY 20 off"** applies. This combination satisfies the first true condition in the ordered evaluation, overriding other possibilities.  

**Key Observations**:  
- **Supported by**: Trajectory H16 (correct submission).  
- **Untested possibilities**: Whether other conditions (e.g., involving `f` or `e`) could also trigger "CNY 20 off" in different scenarios.  
- **Rules out**: The promotion is not triggered by `a` (non-first order), `c` (website channel), or `e` (no store-brand items).  

**Future Guidance**: Prioritize checking for **(b AND d)** first when evaluating promotions for Members with high subtotals. If false, proceed to test other conditions.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17:**

- **Observations:**  
  When `a` (first order) and `b` (member status) are both true, the promotion "Double points" is applied. This is supported by trajectory H17, where all six facts are true, and "Double points" was correctly selected.  

- **Untested Possibilities:**  
  Other combinations (e.g., `c` + `d` or `e` + `f`) might also trigger promotions, but no evidence rules them out here.  

- **Guidance:**  
  Prioritize conditions involving `a` and `b` first, as they directly map to "Double points" in this case. If `a` and `b` are true, apply "Double points" unless overridden by a higher-priority condition.  

- **Unresolved Alternatives:**  
  The exact structure of the three conditions is unknown, so alternative mappings (e.g., `c` + `d` for "Free shipping") remain possible but unconfirmed.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
- **Observations**: When `a` (first order) and `d` (subtotal ≥ CNY 200) are both true, the promotion "CNY 20 off" is applied.  
- **Established Rule**: The first condition likely checks for `a AND d` → "CNY 20 off".  
- **Untested Possibilities**: Other conditions (e.g., `c AND f` for "Free shipping" or `e AND b` for "Double points") may override this if evaluated earlier, but they are not triggered here.  
- **Instance-Specific Guidance**: Prioritize checking if `a` and `d` are true first. If so, apply "CNY 20 off".  
- **Unresolved Alternatives**: Cannot confirm if `d` alone (without `a`) would also trigger this promotion, as this case only tests the combination of `a` and `d`.  

**Cited Trajectory**: H18 (correct submission: "CNY 20 off").
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19:**

**Observations:**  
- The customer is a **Member** (b) and placed the order via the **App** (c).  
- The **merchandise subtotal is <CNY 200** (d is false), no **store-brand items** (e is false), and the order was placed on a **weekday** (f is false).  

**Key Inference:**  
The only true facts (b and c) must be part of a condition that maps to a promotion other than "Free shipping." Since the submitted "Free shipping" was incorrect, the promotion must be **"Double points"** or **"No promotion"**. However, the conditions likely prioritize **"Double points"** for members using the app (b AND c), as this combination is true here.  

**Unresolved Alternative:**  
If the conditions instead use **"d" (subtotal ≥ CNY 200)** as a higher-priority condition, the default "No promotion" would apply. But the feedback confirms "Free shipping" is invalid, so **"Double points"** is more likely the correct label.  

**Guidance for Future Cases:**  
If a customer is a **Member** and uses the **App**, prioritize **"Double points"** unless higher-priority conditions (e.g., subtotal ≥ CNY 200) are met. Avoid assuming "Free shipping" applies without verifying **d** (subtotal) or **e/f** (store-brand/weekend).  

**Cited Trajectory ID:** H19 (incorrect submission of "Free shipping").
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If an order is placed via the app (c) and includes a store-brand item (e), a promotion applies. This combination (c AND e) is sufficient to trigger a promotion, ruling out "No promotion."  

**Observations:**  
- Trajectory H20 confirms that (c: true) and (e: true) are both true, satisfying a condition that maps to a promotion (not "No promotion").  
- The submitted label "No promotion" was incorrect because the first condition (c AND e) is met.  

**Unresolved Alternatives:**  
- The exact promotion (e.g., "Double points," "CNY 20 off," or "Free shipping") triggered by (c AND e) is not determined here.  
- Other conditions (e.g., involving f or d) are untested in this case.  

**Instance-Specific Guidance:**  
Prioritize checking if (c AND e) is true first, as it directly overrides the default "No promotion."
</trajectory_skill>