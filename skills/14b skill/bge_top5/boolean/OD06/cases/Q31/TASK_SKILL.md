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

<trajectory_skill id="H08">


**Skill:**  
If the customer is a member (b) but lacks other required factors (e.g., app usage, store-brand items, weekend orders, or sufficient subtotal), no promotion applies.  

**Observations:**  
- **b (Member)** is true, but **c (app)**, **d (CNY 200+)**, **e (store-brand)**, and **f (weekend)** are all false.  
- The default "No promotion" was correct, confirming that none of the three ordered conditions were met.  

**Unresolved Alternatives:**  
- The three conditions might involve combinations like **(c AND e)**, **(d OR f)**, or **(b AND d)**, but this case rules out any condition requiring **c**, **d**, **e**, or **f**.  
- Trajectory H08 supports the rule: **Membership alone is insufficient** without additional triggers.  

**Future Guidance:**  
Check if the order meets any of the three conditions in sequence. If not, default to "No promotion."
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