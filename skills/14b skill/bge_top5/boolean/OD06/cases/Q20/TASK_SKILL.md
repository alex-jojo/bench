<trajectory_skill id="H01">


**Skill for Instance H01**  
If the order is placed via the app (`c`) **and** includes a store-brand item (`e`), then "Free shipping" applies. This is supported by trajectory H01, where both `c` and `e` were true, and the correct label was "Free shipping".  

**Unresolved Alternatives**  
- Other conditions (e.g., `a` with `d`, or `b` with `f`) are untested in this case and could map to other promotions.  
- The exact structure of the three conditions remains partially unknown, as only one condition was triggered here.  

**Instance-Specific Guidance**  
Prioritize checking for combinations of `c` (app) and `e` (store-brand item) first, as they directly map to "Free shipping" in this case.
</trajectory_skill>

<trajectory_skill id="H05">


**Skill for Instance H05**  
When a customer is a **Member** (b), places an order on **Saturday/Sunday** (f), and has a **merchandise subtotal ≥ CNY 200** (d), the promotion applied is **Free shipping**. This is inferred from the true facts (b, d, f) and the feedback ruling out "CNY 20 off". The combination of **d AND f** likely triggers "Free shipping" as the first applicable condition, overriding other possibilities.  

**Unresolved Alternatives**:  
- The exact condition order (e.g., whether **d AND f** precedes **b AND d**) remains uncertain.  
- No evidence rules out **Double points** (b AND f) or **CNY 20 off** (b AND d) as potential alternatives.  

**Cite**: Feedback for H05 confirms "CNY 20 off" is incorrect, supporting **Free shipping** as the correct label for this case.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
If the order was placed via the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**.  

**Observations from H07:**  
- `order_channel` = "App" (fact **c** is true)  
- `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 ≥ 200 (fact **d** is true)  
- These two facts likely trigger the first condition mapping to **"Free shipping"**.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `order_day` or `product_brands`) remain untested in this case.  
- The exact structure of the three conditions and default is not fully determined, but this rule aligns with the feedback.  

**Instance-Specific Guidance:**  
Prioritize checking for **app + subtotal ≥ 200** first, as this combination directly maps to **"Free shipping"** in this instance.
</trajectory_skill>

<trajectory_skill id="H16">


**Provisional Skill (Instance-specific):**  
When the customer is a *Member* (b) **and** the order includes a *store-brand item* (e), the applicable promotion is **"CNY 20 off"** (not "Double points"). This rules out the submitted label "Double points" for this case.  

**Supporting Evidence:**  
- Trajectory H16 confirms:  
  - `membership_status = "Member"` (b = true)  
  - `product_brands = "Includes a store-brand item"` (e = true)  
  - `order_day = "Saturday"` (f = true)  
- The submitted label "Double points" was incorrect, implying that the combination (b AND e) does **not** map to "Double points" but instead to another label (likely "CNY 20 off").  

**Unresolved Alternatives:**  
- The exact conditionals for "CNY 20 off" remain ambiguous (could involve `f` or other facts).  
- No evidence yet links (b AND e) to "Free shipping" or "No promotion".  

**Future Guidance:**  
For orders with **b AND e**, prioritize "CNY 20 off" over "Double points". If conditions involve `f` (weekend) or `d` (subtotal ≥ 200), reassess based on those.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20**  
If the order was placed via the app **and** includes a store-brand item, then **"Free shipping"** applies.  

**Observations:**  
- **c (App)** and **e (store-brand item)** are both true in this case.  
- The submitted label **"Free shipping"** was confirmed correct, indicating this combination triggers that promotion.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving subtotal, membership, or order day) are not tested here.  
- The exact logic for other labels (e.g., "Double points" or "CNY 20 off") remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize checking for **c AND e** first in future cases, as this combination directly maps to **"Free shipping"** in this instance.
</trajectory_skill>