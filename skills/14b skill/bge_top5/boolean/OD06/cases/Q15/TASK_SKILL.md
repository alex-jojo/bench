<trajectory_skill id="H05">


**Skill for Instance H05**  
When a customer is a **Member** (b), places an order on **Saturday/Sunday** (f), and has a **merchandise subtotal ≥ CNY 200** (d), the promotion applied is **Free shipping**. This is inferred from the true facts (b, d, f) and the feedback ruling out "CNY 20 off". The combination of **d AND f** likely triggers "Free shipping" as the first applicable condition, overriding other possibilities.  

**Unresolved Alternatives**:  
- The exact condition order (e.g., whether **d AND f** precedes **b AND d**) remains uncertain.  
- No evidence rules out **Double points** (b AND f) or **CNY 20 off** (b AND d) as potential alternatives.  

**Cite**: Feedback for H05 confirms "CNY 20 off" is incorrect, supporting **Free shipping** as the correct label for this case.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Instance H06**  
If the customer is a first-time order (a), a member (b), and the order includes a store-brand item (e), then apply **"Double points"**.  

**Observations**:  
- Trajectory H06 confirms that `a`, `b`, and `e` being true triggers **"Double points"**.  
- The order was placed on Saturday (`f`), but this fact is not part of the condition that activated the promotion here.  
- Other facts (`c` false, `d` false) are irrelevant to this case.  

**Unresolved Alternatives**:  
- It is unclear whether `f` (weekend order) could independently trigger another promotion (e.g., "Free shipping") in other scenarios.  
- The role of `c` (order channel) and `d` (subtotal) in other conditions remains untested here.  

**Instance-Specific Guidance**:  
Prioritize checking for the combination of `a`, `b`, and `e` first, as this directly maps to **"Double points"** in this case.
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

<trajectory_skill id="H13">


**Skill:**  
When an order has a merchandise subtotal ≥ CNY 200 **and** includes a store-brand item (conditions `d` and `e`), the promotion applied is **"CNY 20 off"**.  

**Observations:**  
- This order meets `d` (CNY 218 subtotal) and `e` (store-brand item), triggering the second condition.  
- The submitted "Free shipping" was incorrect because the order was placed on **Wednesday** (`f` is false), ruling out weekend-specific promotions.  
- The default promotion ("No promotion") is only used if **all three conditions** are false.  

**Unresolved Alternatives:**  
- The exact mapping of facts to conditions (e.g., which facts compose the three conditions) is not fully known, as only the outcome of this instance is observed.  
- Other conditions (e.g., `a`, `b`, `c`) might still be relevant in different scenarios but were not triggered here.  

**Instance-Specific Guidance:**  
For orders with `d` and `e` true, prioritize **"CNY 20 off"** over other promotions. Verify the order day (`f`) to avoid misapplying weekend-specific offers.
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