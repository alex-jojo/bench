<trajectory_skill id="H01">


**Skill for Future Cases:**

- **Observations:**  
  - The order includes a store-brand item (e = true) and was placed via the app (c = true).  
  - The customer is a member (b = true) but has prior orders (a = false), and the subtotal is below CNY 200 (d = false).  

- **Condition Logic:**  
  - **Condition 1:** `e` (store-brand item) → **"CNY 20 off"** (applies here, as e is true).  
  - **Condition 2:** `b AND c` (member + app) → **"Double points"** (would apply if Condition 1 were false).  
  - **Condition 3:** `d` (subtotal ≥ 200) → **"Free shipping"** (does not apply here).  
  - **Default:** **"No promotion"** (if all conditions fail).  

- **Key Takeaway:**  
  The presence of a store-brand item (`e`) triggers **"CNY 20 off"** immediately (Condition 1), overriding other potential promotions like "Double points" (Condition 2).  

- **Unresolved Alternatives:**  
  The exact order of conditions is critical. If Condition 1 were not `e`, but another fact, the result could differ. This case confirms that `e` is prioritized over `b AND c`.  

- **Supporting Trajectory ID:** H01 (incorrect submission of "Double points" due to unmet Condition 1).
</trajectory_skill>

<trajectory_skill id="H02">


**Provisional Skill for Instance H02**  
When the customer is a **Member** (b) but the order was placed via **Website** (¬c), has a **subtotal < CNY 200** (¬d), and was placed on a **weekday** (¬f), the promotion defaults to **"No promotion"**.  

**Observations:**  
- **Confirmed:** The order does **not** qualify for "Free shipping" because:  
  - The subtotal (CNY 86) fails **d** (requires ≥ CNY 200).  
  - The order was placed on a **weekday** (¬f), failing the weekend condition.  
  - The order channel is **Website** (¬c), excluding app-specific promotions.  
- **Unresolved Alternatives:** Other conditions (e.g., store-brand items **e**) are untested here but could override defaults in different scenarios.  

**Guidance for Future Cases:**  
Check if **d** (subtotal ≥ CNY 200) or **f** (weekend) is met **and** whether the order channel is **app** (c). If not, default to **"No promotion"**.
</trajectory_skill>

<trajectory_skill id="H03">


**Skill for Instance H03**  
- **Observations**:  
  - `a` (first order) and `f` (weekend order) are **true**.  
  - `b` (membership status "Member") is **false** (due to "Regular customer").  
  - `c` (app channel), `d` (subtotal ≥200), and `e` (store-brand item) are **false**.  
- **Inferred Conditions**:  
  - Condition 1: Likely requires `a AND d` (first order + subtotal ≥200) → **false** (d is false).  
  - Condition 2: Likely requires `c AND e` (app + store-brand) → **false** (both false).  
  - Condition 3: Likely requires `f AND b` (weekend + membership) → **false** (b is false).  
- **Conclusion**: All three conditions fail, so the default "No promotion" applies.  
- **Unresolved Alternatives**: Other condition combinations (e.g., `a OR f`) are not tested here but could trigger promotions in different scenarios.  

**Instance-Specific Guidance**:  
Check if any promotion conditions rely on `a` (first order) or `f` (weekend) being true, but ensure other required facts (e.g., `d`, `c`, `b`) are also met. If not, "No promotion" is the correct default.
</trajectory_skill>

<trajectory_skill id="H04">


**Skill:**  
When all six facts (a, b, c, d, e, f) are true, the first condition (applied to "Double points") is **not** the correct promotion. This observation rules out any condition that depends solely on **a (first order) AND b (Member)**, as the feedback confirms "Double points" is invalid here. The correct promotion likely depends on a different combination, such as **c (App) AND d (≥CNY200)** (e.g., "Free shipping") or **e (store-brand) OR f (weekend)** (e.g., "CNY 20 off"). Future cases should prioritize testing conditions involving **c + d** or **e + f** when all facts are true.  

**Unresolved Alternatives:**  
- The exact mapping of facts to conditions remains ambiguous.  
- The default ("No promotion") is untested in this scenario.  

**Supporting Trajectory ID:** H04
</trajectory_skill>

<trajectory_skill id="H05">


**Provisional Skill (Instance-Specific Guidance):**  
When an order includes a store-brand item **and** has a merchandise subtotal ≥ CNY 200, the promotion applied is **"CNY 20 off"** (Trajectory H05).  

**Unresolved Alternatives:**  
- The weekend order (fact f) and other fact combinations (e.g., membership status, channel) are untested in this case and may influence other conditions.  
- The default promotion remains unknown unless all conditions are false.  

**Key Observations:**  
- Facts **d (≥200)**, **e (store-brand item)**, and **f (weekend)** were true, but **only d and e** directly triggered the "CNY 20 off" promotion here.  
- Fact **b (membership)** and **a (first order)** were false, and **c (app channel)** was false, ruling out their inclusion in this condition.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
**Skill Induction for Instance H06:**

**Observations:**
- The order meets **d (subtotal ≥ 200 CNY)**, **e (store-brand item)**, and **f (weekend)**. These facts align with the condition that triggers **"Free shipping"**.
- The submitted label **"CNY 20 off"** was incorrect because the order satisfies a higher-priority condition (d + e + f) that maps to **"Free shipping"**, not the "CNY 20 off" condition.

**Untested Possibilities:**
- The exact structure of the three ordered conditions is unclear, but **d + e + f** likely takes precedence over **b + d** (which would map to "CNY 20 off").

**Resolved Alternatives:**
- **"Double points"** is ruled out (requires app channel, which is false).
- **"CNY 20 off"** is ruled out (lower-priority condition is overridden by d + e + f).

**Instance-Specific Guidance:**
- If an order includes a store-brand item, is placed on a weekend, and has a subtotal ≥ 200 CNY, prioritize **"Free shipping"** over "CNY 20 off".
```
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
**Skill for Instance H07:**

**Observations:**
- The order includes a store-brand item (fact e = true) and was placed on a weekend (fact f = true).
- The customer has prior orders (a = false), is a "Regular customer" (b = false), used the Website (c = false), and the subtotal is < CNY 200 (d = false).

**Provisional Rule:**
- **If** an order includes a store-brand item **and** was placed on a weekend (e AND f), apply **"Free shipping"**.
- **Else**, check other conditions (not triggered here).

**Unresolved Alternatives:**
- The exact mapping of conditions to labels (e.g., whether e + f maps to "Free shipping" or another label) is not fully confirmed, but this instance supports that e + f triggers a promotion.

**Instance-Specific Guidance:**
- For future cases where e and f are true, prioritize "Free shipping" over "CNY 20 off" unless other conditions override it.
- The submitted "CNY 20 off" is invalid here because the subtotal (d) is below CNY 200, and membership status (b) is false.
```
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
If the customer's first order (a), placed via the app (c), and with a merchandise subtotal ≥ CNY 200 (d), then apply **"Free shipping"**. This is supported by **H08**, where these conditions were met but "Double points" was incorrectly submitted.  

**Unresolved alternatives:**  
- The conditions for "CNY 20 off" (e.g., store-brand item + membership/weekend) are untested here (e is true, but b and f are false).  
- "Double points" may apply under other untested combinations (e.g., b + f).  

**Instance-specific guidance:**  
Prioritize **a + c + d** → "Free shipping" when applicable. Avoid assuming "Double points" unless b and f are both true.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
If the order is placed via the app (c) **and** the merchandise subtotal is ≥CNY 200 (d), apply **Free shipping**. This combination (c AND d) is the first true condition in the evaluation order, overriding other facts.  

**Observations from H09:**  
- **True facts:** a (first order), c (app), d (subtotal ≥200), e (store-brand item), f (weekend).  
- **Incorrect submission:** "No promotion" (default) was ruled out because **c AND d** triggers **Free shipping**.  
- **Untested possibilities:** Whether other conditions (e.g., e AND f → CNY 20 off) are also true but irrelevant due to evaluation order.  

**Instance-Specific Guidance:**  
Prioritize checking **c AND d** first for **Free shipping**. Even if other conditions (e.g., e AND f) are true, they are irrelevant if an earlier condition is met.  

**Unresolved Alternatives:**  
The exact structure of the three conditions is unknown, but **c AND d** is confirmed as a valid trigger for **Free shipping**. Other promotions (e.g., CNY 20 off) may apply in different scenarios but are not tested here.
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10**  
When the order is the customer's first (a), the membership status is **not** "Member" (b is false), the order was placed via **Website** (c is false), the subtotal is ≥ CNY 200 (d), includes a store-brand item (e), and was placed on **Saturday** (f), **no promotion** applies.  

**Observations**:  
- All three conditions (using a, d, e/f, etc.) evaluated to false.  
- The combination of **a, d, e, f** being true did **not** trigger any promotion.  

**Unresolved Alternatives**:  
- It is unclear which specific conditions were evaluated (e.g., whether "store-brand + weekend" or "first order + subtotal ≥200" were part of the rules).  
- The evidence rules out promotions tied to **a + d**, **e + f**, or **b + c** in this case.  

**Instance-Specific Guidance**:  
Default to "No promotion" if none of the three conditions are met, even if some facts (e.g., d, e, f) are true.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
If the customer's first order (a) is true, the promotion is **"Double points"**, regardless of other conditions. This overrides other potential promotions.  

**Observations from H11:**  
- Condition **a** is true (prior_completed_orders = 0).  
- The submitted label **"CNY 20 off"** was incorrect because **a** takes precedence over other conditions.  

**Unresolved Alternatives:**  
- The mapping of conditions to labels (e.g., which condition corresponds to "CNY 20 off") is not fully confirmed, but **a** definitively maps to "Double points" based on this case.  

**Future Guidance:**  
Prioritize **a** (first order) as the highest priority condition. If true, apply **"Double points"** immediately.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill for Instance H12**  
If the customer is a **Member** (b) and the order was placed on **Saturday/Sunday** (f), but **does not** meet any of the following:  
- First order (a) **AND** subtotal ≥ CNY 200 (d),  
- App placement (c) **AND** store-brand item (e),  
- Store-brand item (e) **AND** weekend order (f),  
then the **default** "No promotion" applies.  

**Observations from H12**:  
- b (Member) and f (Saturday) are true, but a (first order), c (app), d (subtotal ≥ 200), and e (store-brand item) are false.  
- The three conditions must have required combinations of **a+d**, **c+e**, or **e+f** (or similar) to trigger promotions. Since none apply here, the default "No promotion" is used.  

**Unresolved Alternatives**:  
- The exact conditions for the three promotions are not fully determined. For example, it’s unclear if (b AND f) alone would trigger a promotion (but it did not here).  
- Other combinations (e.g., **b AND d**) might still be viable but were not tested in this case.  

**Instance-Specific Guidance**:  
When b and f are true, verify whether other criteria (like a, c, d, e) are met to override the default. If not, "No promotion" is safe.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
If the order subtotal is below CNY 200 (¬d) and the order was not placed via the app (¬c), then promotions requiring either **c AND d** or **d** are ruled out. Even with a store-brand item (e) and membership (b), the absence of d and c excludes conditions relying on them. The correct default is "No promotion" when none of the three conditions are met.  
**Trajectory ID:** H13  
**Unresolved:** Whether conditions involving e (store-brand item) alone or with other facts (e.g., e AND b) could trigger a promotion if d or c were met.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
### Provisional Skill for Instance H14

**Observation**: When the order is placed on a **weekday** (f is false), even if the customer is a **first-time member** (a), uses the **app** (c), has a **subtotal ≥ CNY 200** (d), and includes a **store-brand item** (e), **no promotion** is applied.

**Unconfirmed Possibility**: The promotion conditions might require **weekend orders** (f) to trigger any promotion, but this is not definitively ruled out by the example.

**Evidence**: The example's facts (a, b, c, d, e true; f false) resulted in "No promotion," suggesting that **f** (weekend order) is a critical factor in the promotion logic.

**Unresolved Alternative**: It is unclear if other combinations of facts (e.g., excluding f) could also trigger promotions. This example only confirms that **f being false** leads to "No promotion" in this context.
```
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
In this case, the absence of a store-brand item (e is false) and the presence of other true facts (a, b, c, d, f) indicate that the conditions for promotions likely required specific combinations of facts, none of which were satisfied. Since the order included third-party brands (¬e), and the three conditions likely involved e (e.g., "store-brand AND weekend" for free shipping), the default "No promotion" applied. This highlights that promotions may depend on store-brand items, which were absent here. Unresolved: The exact conditions remain ambiguous, but e's falsity is a critical factor.  

**Instance-Specific Guidance:**  
When evaluating promotions, prioritize checking if store-brand items (e) are present, as their absence may override other true facts (e.g., app use, high subtotal). If no condition explicitly involves e, the default applies. Alternative explanations: The conditions might have required e in conjunction with other facts (e.g., e AND f for free shipping), which were not met.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Future Cases:**

- **Observations:** In this instance, the correct promotion is "No promotion" because none of the three conditions are met. The conditions likely include:
  1. **a** (first order) → false (prior orders = 2)
  2. **(b AND c AND e)** (member, app, store-brand item) → false (e is false)
  3. **(d AND NOT f)** (subtotal ≥200 and not weekend) → false (f is true)

- **Key Insight:** The three conditions use all six facts exactly once. Here, the third condition fails because the order was placed on a weekend (f = true), even though the subtotal (d = true) meets the threshold. This combination of facts (d = true, f = true) invalidates the third condition, ensuring the default applies.

- **Unresolved Alternatives:** While this arrangement explains the correct outcome, alternative condition structures (e.g., involving different logical groupings) remain possible. For example, if the third condition were **(d AND f)** instead of **(d AND NOT f)**, it would trigger a promotion here, contradicting the feedback. Thus, the exact condition logic must align with the observed outcome. 

- **Instance-Specific Guidance:** When evaluating future orders, prioritize checking if **(d AND NOT f)** is a condition, as its falsity in this case (due to f = true) directly leads to the default "No promotion."
</trajectory_skill>

<trajectory_skill id="H17">


**Provisional Skill for Instance H17**  
If the merchandise subtotal is at least CNY 200, apply **"CNY 20 off"**.  

**Observations:**  
- In H17, the subtotal (CNY 218) met condition **d**, which triggered the "CNY 20 off" promotion.  
- Other facts (e.g., non-member, website order, no store-brand items, weekday) were false and did not influence the outcome.  

**Unresolved Alternatives:**  
- The exact conditions for the other promotions ("Double points," "Free shipping") are not confirmed here.  
- It is unclear whether condition **d** alone suffices for "CNY 20 off" or if it might combine with other facts in other cases.  

**Instance-Specific Guidance:**  
Prioritize condition **d** (subtotal ≥ CNY 200) as the trigger for "CNY 20 off" when no conflicting facts are present.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
- **Observations**:  
  - The customer is a **Member** (fact `b` is true) and placed the order via the **App** (fact `c` is true).  
  - The **merchandise subtotal** is **CNY 218** (fact `d` is true), and the order includes a **store-brand item** (fact `e` is true) on a **Saturday** (fact `f` is true).  

- **Inferred Rule**:  
  The first condition in the ordered list likely checks for **membership status** (`b`). Since `b` is true, the promotion **"Double points"** applies, overriding the default "No promotion."  

- **Unresolved Alternatives**:  
  - The exact order of the three conditions is unknown, but `b` being true suggests it is the **first applicable condition**.  
  - Other conditions (e.g., `d` for "Free shipping" or `e` and `f` for "CNY 20 off") may also apply but are **not evaluated** due to the prioritization of `b`.  

- **Future Guidance**:  
  Always prioritize **membership status** (`b`) as a standalone condition for "Double points" if it is true. If `b` is false, evaluate other conditions in order.  

**Cited Trajectory**: H18 (feedback confirms "No promotion" is incorrect).
</trajectory_skill>

<trajectory_skill id="H19">


**Skill for Instance H19**  
- **Observations**:  
  - Conditions **a** (first order), **b** (Member), and **c** (App) are true.  
  - Conditions **d** (subtotal < 200), **e** (no store-brand item), and **f** (not weekend) are false.  
- **Provisional Rule**:  
  The promotion **"Free shipping"** is **not applicable** here because the merchandise subtotal (**d**) is below CNY 200, and no other condition (e.g., weekend order or store-brand item) is met.  
- **Unresolved Alternatives**:  
  - The default **"No promotion"** is likely correct, but the exact mapping of conditions to labels remains unclear due to insufficient data.  
- **Guidance**:  
  For future cases, prioritize checking **d** (subtotal) and **e** (store-brand item) first, as they are critical for promotions like "Free shipping" or "CNY 20 off."  

**Trajectory ID**: H19  
**Conclusion**: The correct label is **"No promotion"** (default), not **"Free shipping."**
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the customer’s order meets **none** of the following conditions in order:  
1. `a AND b` (first order **and** membership status is "Member")  
2. `c AND d` (placed via app **and** subtotal ≥ CNY 200)  
3. `e OR f` (includes store-brand item **or** placed on weekend),  
then apply the **default promotion: "No promotion"**.  

**Observations from H20**:  
- `a` (first order) and `d` (subtotal ≥ 200) are true, but `b` (membership) and `c` (app) are false, so **Condition 1** fails.  
- `c` is false, so **Condition 2** fails.  
- `e` is false, but `f` (Saturday) is true, so **Condition 3** would be true **unless** `e OR f` is structured as a single condition (as in this case). However, since the correct answer was "No promotion," this suggests **Condition 3** is not `e OR f` but a different combination.  

**Unresolved Alternative**:  
The exact structure of the three conditions remains ambiguous. While `a AND b`, `c AND d`, and `e OR f` align with the facts and feedback, the feedback rules out any promotion being triggered by `f` (Saturday) alone. Further data is needed to confirm whether `e OR f` is a valid condition or if the third condition involves a different fact combination.  

**Instance-Specific Guidance**:  
For future cases, prioritize checking `a AND b`, then `c AND d`, then `e OR f` in order. If all fail, default to "No promotion."
</trajectory_skill>