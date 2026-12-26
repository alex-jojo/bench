<trajectory_skill id="H01">


**Skill for Instance H01**  
If the order is placed via the app **AND** includes a store-brand item, apply **"CNY 20 off"**.  

**Observations:**  
- **c (App)** and **e (store-brand item)** are both true in this case, triggering the promotion.  
- Other facts (a, b, d, f) are false, ruling out promotions tied to them.  

**Unresolved Alternatives:**  
- No evidence confirms whether "CNY 20 off" applies only to this specific combination of facts or if other conditions (e.g., `c OR e`) could also trigger it.  
- The default ("No promotion") is not ruled out for cases where none of the three conditions are met.  

**Supporting Trajectory ID:** H01.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Induction for Instance H02

**Observations:**
- The customer has **2 prior completed orders** (a = false).
- Membership status is **"Member"** (b = true).
- Order placed via **App** (c = true).
- Merchandise subtotal is **CNY 218** (d = true).
- Product brands are **third-party only** (e = false).
- Order placed on **Wednesday** (f = false).

**Condition Evaluation:**
- The three conditions and default must use all six facts exactly once. The submitted label **"Double points"** was incorrect, so the correct promotion must map to a different condition.

**Key Insight:**
The combination **b (Member) + c (App) + d (Subtotal ≥ 200)** is true here. If this combination had triggered **"Double points"**, the feedback would not rule it out. Since it was ruled out, the promotion likely maps to a **different condition** involving these facts (e.g., **"CNY 20 off"** or **"Free shipping"**).

**Unresolved Alternatives:**
- The exact mapping of conditions to promotions remains ambiguous. For example:
  - **Condition 1**: "b AND c AND d" → "CNY 20 off" (matches this case).
  - **Condition 2**: "e OR f" → "Free shipping" (false here).
  - **Default**: "No promotion" (unlikely, as d is true).

**Instance-Specific Guidance:**
- When **b (Member) + c (App) + d (Subtotal ≥ 200)** is true, prioritize **"CNY 20 off"** over **"Double points"**. Avoid assuming "Double points" applies unless explicitly tied to **a (first order)** or **e/f (store-brand/weekend)**.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
When the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact `d`), the promotion applied is **"Free shipping"**.  

**Observations**:  
- Fact `d` is true (CNY 218 subtotal).  
- All other facts (`a`, `b`, `c`, `e`, `f`) are false.  
- The correct label "Free shipping" aligns with the first condition being satisfied by `d`.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., combinations of facts not tested here).  
- The exact mapping of facts to conditions remains partially ambiguous without full condition definitions.  

**Instance-Specific Guidance**:  
Prioritize fact `d` (subtotal ≥ CNY 200) as the trigger for "Free shipping" in this case.
</trajectory_skill>

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
- **Observation**: The order includes a store-brand item (e = true), and all other facts (a, b, c, d, f) are false. The submission of "No promotion" was incorrect.  
- **Inference**: Since the default is "No promotion" and the submission was wrong, one of the three conditions must apply. The only true fact (e) likely triggers a promotion.  
- **Unresolved Possibility**: The promotion could be "CNY 20 off" (if e is tied to that condition) or another label, but the mapping of conditions to labels remains ambiguous.  
- **Action**: Future cases with e = true should avoid "No promotion" and prioritize promotions linked to store-brand items.  

**Note**: This skill is provisional due to insufficient data on how e maps to specific promotions. Further observations are needed to confirm the exact condition-label relationship.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
- **Observations**:  
  - **a (first order)** and **c (app order)** are true.  
  - **b (membership)**, **d (subtotal ≥ 200)**, **e (store-brand item)**, and **f (weekend order)** are false.  
- **Condition Mapping**:  
  - The first condition likely checks **a AND c**, which is true here, mapping to **"CNY 20 off"**.  
  - Other conditions (e.g., involving **d**, **e**, or **f**) are false, so they are ruled out.  
- **Unresolved Alternatives**:  
  - The exact logic for the other two conditions (e.g., whether they involve **b OR f** or **d AND e**) remains unspecified.  
  - The default ("No promotion") is only used if all three conditions are false.  

**Future Guidance**:  
If an order is a customer's first order (**a**) and placed via the app (**c**), apply **"CNY 20 off"**. Other conditions (e.g., involving **d**, **e**, or **f**) must be evaluated if **a** and **c** are false.  

**Supporting Trajectory**: H05 (correct submission confirms this rule).
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill:**  
When an order includes a store-brand item (`e`) **and** was placed on a weekend (`f`), the promotion applied is **"Free shipping"**.  

**Observations:**  
- This instance confirms that the combination of `e` (store-brand item) and `f` (weekend) triggers "Free shipping" (trajectory ID: H06).  
- The other facts (`d` = subtotal ≥ CNY 200) were also true but were not part of the condition that triggered the promotion, as the evaluation prioritized the first true condition.  

**Unresolved Alternatives:**  
- It is unclear whether other combinations (e.g., `d` + `e`, `d` + `f`, or `e` + `c`) could also trigger "Free shipping" in different scenarios. This example only confirms the `e` + `f` pairing.  

**Instance-Specific Guidance:**  
For future cases where `e` and `f` are true, prioritize "Free shipping" unless a higher-priority condition (e.g., `d` + `e`) is explicitly defined and evaluated first.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill for Instance H07**  
If the order includes a store-brand item **and** the merchandise subtotal is at least CNY 200 (conditions `d` and `e`), apply **"CNY 20 off"**. This overrides other conditions (e.g., membership/app usage) because it is the first true condition in the evaluation order.  

**Key Observations**  
- Trajectory H07 has `d` (subtotal ≥ 200) and `e` (store-brand item) both true.  
- The submitted label **"Double points"** was incorrect, ruling out conditions that would trigger it (e.g., `b` and `c` alone).  
- The correct promotion is **"CNY 20 off"**, implying the first condition prioritizes `d` and `e` over `b` and `c`.  

**Unresolved Alternatives**  
- The exact ordering of conditions (e.g., whether `d` and `e` are the first condition) is inferred but not explicitly confirmed.  
- Other conditions (e.g., `f` for weekend) may still apply if `d` and `e` are false, but they are not tested here.  

**Future Guidance**  
Prioritize checking for `d` (subtotal ≥ 200) and `e` (store-brand item) first. If both are true, apply **"CNY 20 off"** regardless of other factors.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
- **Observations**:  
  - `b` (Member) is **true**; `d` (subtotal ≥ CNY200) is **true**; `f` (weekend order) is **true**.  
  - The submitted label "CNY 20 off" was **incorrect**, indicating the promotion triggered by **Condition 1** (likely `f AND d`) applies instead.  

- **Provisional Rule**:  
  If an order is placed on **Saturday/Sunday** (`f`) **and** has a subtotal ≥ CNY200 (`d`), the promotion is **"Free shipping"** (not "CNY 20 off").  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to labels (e.g., whether `f AND d` maps to "Free shipping" or another label) is **not fully confirmed**, but the feedback rules out "CNY 20 off" as the correct label here.  
  - The order of conditions (which combination is evaluated first) is critical but **not explicitly defined** in the task.  

- **Future Guidance**:  
  Prioritize checking for weekend orders (`f`) and high subtotal (`d`) first, as they may override other conditions like membership (`b`).
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
For orders with `prior_completed_orders=0` (a) and `membership_status="Member"` (b), but placed via **Website** (¬c), with **subtotal < CNY 200** (¬d) and **no store-brand items** (¬e), **no promotion** applies.  

**Observations:**  
- Condition 1 (e.g., `a AND e`) fails (¬e).  
- Condition 2 (e.g., `b AND d`) fails (¬d).  
- Condition 3 (e.g., `c AND f`) fails (¬c, ¬f).  
- Default applies: **No promotion**.  

**Unresolved alternatives:**  
The exact conditions for "Free shipping" are unclear, but this case confirms it does **not** apply when `e` is false.  

**Instance-specific guidance:**  
Check for store-brand items (e) and subtotal ≥ CNY 200 (d) when evaluating "Free shipping". If both are false, default to "No promotion".  

**Cited trajectory:** H09 (incorrect submission of "Free shipping" confirmed as invalid).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
If the customer is a **Member** (`b`) **and** placed the order via the **App** (`c`), then the promotion **"CNY 20 off"** applies.  

**Observations from H10**:  
- `b` (Membership: "Member") and `c` (App order) are **true**.  
- Other facts (`a`, `d`, `e`, `f`) are **false**.  
- The correct label "CNY 20 off" was applied, confirming the rule: **(b AND c)** → "CNY 20 off".  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., `d` or `e`) being part of the logic for other promotions.  
- The order of conditions matters; if `(b AND c)` is the **first** evaluated condition, it overrides others.  

**Future Guidance**:  
For cases where `b` and `c` are true, prioritize **"CNY 20 off"** unless a higher-priority condition (not tested here) overrides it.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
When the customer's first order (a) and merchandise subtotal ≥ CNY 200 (d) are both true, "Double points" is applied before evaluating other conditions. The presence of store-brand items (e) and weekend orders (f) does not override this.  

**Observations:**  
- Trajectory H11 confirms that a, d, e, f are all true.  
- The submitted "Free shipping" was incorrect because the first applicable condition (a AND d) triggers "Double points", not "Free shipping".  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels remains partially ambiguous (e.g., whether "Free shipping" depends on e AND f or another combination).  
- Further data is needed to confirm if "CNY 20 off" or "Free shipping" requires different fact combinations.  

**Guidance:**  
Prioritize conditions in order: check for (a AND d) first. If true, apply "Double points" and stop. Otherwise, proceed to evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Future Cases

**Observations:**  
- The order includes a store-brand item (`e = true`) and was placed on a weekend (`f = true`).  
- The submitted label "Double points" was incorrect, ruling out that promotion.  
- Other facts (`a`, `b`, `c`, `d`) are false, so conditions relying on them are not triggered.  

**Inference:**  
The correct promotion likely depends on conditions involving `e` (store-brand item) or `f` (weekend order). Since `e` and `f` are both true, the promotion may be "CNY 20 off" or "Free shipping" (depending on how the conditions map to labels). The default "No promotion" is only applied if all conditions fail, which is not the case here.  

**Unresolved Alternatives:**  
- Whether `e` alone or `f` alone triggers a promotion.  
- The exact mapping of conditions to labels (e.g., whether `e` maps to "CNY 20 off" or "Free shipping").  

**Guidance:**  
Prioritize promotions tied to `e` or `f` when both are true. Avoid "Double points" for non-members or orders without the required channel/app usage.  

**Cited Trajectory:**  
- `H12` (input and feedback confirm the above).
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
When the customer is a **Member** (b), placed the order via the **App** (c), and includes a **store-brand item** (e), but the **merchandise subtotal is < CNY 200** (d is false) and the order was not placed on **Saturday/Sunday** (f is false), **no promotion** applies.  

**Key Observations**  
- **True facts**: a (first order), b (Member), c (App), e (store-brand item).  
- **False facts**: d (subtotal < 200), f (not weekend).  
- The three conditions likely required combinations of **d**, **f**, and/or **b & c & f** (e.g., "d AND e", "b AND c AND f", "a AND f")—all of which are false here.  

**Unresolved Alternatives**  
- The exact conditions are not fully determined, but the evidence rules out promotions tied to **d**, **f**, or **b & c & f**. Other conditions (e.g., "a AND e") might still be untested.  

**Instance-Specific Guidance**  
Prioritize checking **d** (subtotal) and **f** (weekend) first, as their falsity in this case directly led to the default. If either were true, a promotion might have applied.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item (facts **d** and **e**), then "Free shipping" applies.  

**Observations:**  
- In trajectory **H14**, **d** (subtotal ≥ 200) and **e** (store-brand item) were true, and "Free shipping" was correctly applied.  
- Other facts (**a**, **b**, **c**, **f**) did not trigger this promotion here.  

**Unresolved Alternatives:**  
- It is unclear if **d** alone or **e** alone could also trigger "Free shipping" in other cases.  
- The conditions for other promotions (e.g., "Double points," "CNY 20 off") remain untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize checking **d** and **e** together for "Free shipping." Avoid assuming exclusivity of this rule without further evidence.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill Induction (Instance H15):**  
**Observation:** When a customer is a first-time member (`a` and `b` are true) and places an order on a weekend (`f` is true), the promotion is **not** "Double points" (as submitted). This invalidates any condition that would trigger "Double points" based on these three facts.  

**Untested Possibility:** The correct promotion might depend on a condition involving `f` (weekend) combined with another fact (e.g., `c` for app usage or `d` for subtotal). However, since `c` and `d` are false here, and `e` is false, the promotion might default to "No promotion" or another rule.  

**Evidence Rules Out:** A condition where `a` and `b` alone (or with `f`) would trigger "Double points." The feedback confirms this combination does not apply.  

**Future Guidance:** For cases with `a`, `b`, and `f` true, prioritize checking if the promotion depends on additional factors (e.g., `c` or `d`) or defaults to "No promotion." Avoid assuming "Double points" applies here.  

**Unresolved Alternatives:** The correct promotion could be "Free shipping" (if `f` and another fact are tied to it) or "No promotion" (if all conditions fail). Further examples are needed to confirm.  

**Supporting Trajectory ID:** H15.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill:**  
When the customer is a *Member* (b) and the order includes a *store-brand item* (e), but the order was not placed on *Saturday/Sunday* (f is false) and not via the *app* (c is false), and the *subtotal < CNY 200* (d is false), the conditions for promotions are unmet. This case confirms that **"No promotion"** is applied when none of the three ordered conditions (likely involving combinations like `b AND f`, `e AND c`, `d`) are satisfied.  

**Unresolved alternatives:**  
- The exact structure of the three conditions remains ambiguous, but the evidence rules out promotions relying on `b` or `e` alone.  
- Other combinations (e.g., `a AND d`, `c OR f`) may exist but are not tested here.  

**Instance-specific guidance:**  
Check if the three conditions involve:  
1. `a` (first order) → false here.  
2. `b AND f` (member + weekend) → false (f is false).  
3. `e AND c AND d` (store-brand + app + subtotal ≥200) → false (c and d are false).  

Default to **"No promotion"** if all three are unmet.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Future Cases:**

- **Observation:** When the customer's first order (a=1) and placed via app (c=1), the promotion is **"Free shipping"** (Condition 1).  
- **Unconfirmed:** Whether other combinations of a, c, or other facts might also trigger "Free shipping" in edge cases.  
- **Evidence Rules Out:** "Double points" in this case, as the correct promotion is "Free shipping" (Condition 1).  
- **Supporting Trajectory:** H17 (a=1, b=1, c=1, d=0, e=0, f=0).  

**Instance-Specific Guidance:**  
If a=1 and c=1, prioritize **"Free shipping"** over "Double points" or other promotions. Unresolved: Whether "Double points" is tied to a different condition (e.g., b=1 alone).
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the customer is a "Member" (fact **b**), the promotion "CNY 20 off" is applied **unless** a higher-priority condition (e.g., store-brand item + subtotal ≥ CNY 200 or weekend + app order) is met. In this case, the order was placed via Website (¬c) and included third-party brands (¬e), so **b** was the first true condition, triggering "CNY 20 off".  

**Instance-specific guidance:**  
- Check for **b** (membership status) first.  
- If **b** is true and higher-priority conditions (e.g., **d** + **e** or **f** + **c**) are false, apply "CNY 20 off".  
- Unresolved alternatives: Cannot confirm if **b** alone is sufficient or if **a** (first order) might interact with **b** in other cases.  

**Supporting trajectory ID:** H18.
</trajectory_skill>

<trajectory_skill id="H19">


**Provisional Skill for Instance H19**  
If the order was placed via the app **and** the merchandise subtotal is ≥ CNY 200, apply **Free shipping**.  

**Observations from H19**:  
- **True**: `c` (App), `d` (≥ CNY 200).  
- **False**: `b` (Regular customer), `f` (Wednesday).  
- The correct label "Free shipping" matches the condition `c AND d`.  

**Untested Possibilities**:  
- Whether other combinations (e.g., `e AND a` for "Double points") might also apply in different cases.  

**Ruled Out**:  
- Conditions relying on `b` or `f` (e.g., "CNY 20 off") are invalid here.  

**Future Guidance**:  
Prioritize checking `c AND d` first for "Free shipping." If false, evaluate other conditions using remaining facts.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the customer is a **Member** (b) and has **no prior completed orders** (a), apply **"Double points"**.  

**Observations:**  
- **a (first order)** and **b (Member)** are both true.  
- The submitted label **"Free shipping"** is incorrect because the conditions for "Free shipping" (e.g., app usage, subtotal ≥ CNY 200) are not met.  
- **Condition 3** (likely: b AND a → "Double points") applies here, overriding other unmet conditions.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is unclear, but **"Double points"** is confirmed for this case.  
- Other promotions (e.g., CNY 20 off, Free shipping) require unmet criteria (e.g., subtotal ≥ CNY 200, app usage).  

**Cite:** Trajectory H20 confirms **a AND b → "Double points"**.
</trajectory_skill>