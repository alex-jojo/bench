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

<trajectory_skill id="H11">


**Skill for Instance H11**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are true.  
  - `f` (Saturday) is true, but `d` (subtotal ≥200) and `e` (store-brand item) are false.  
  - The submitted label "Free shipping" was incorrect.  

- **Inferred Condition Order**:  
  1. **Condition 1**: `a AND b` → "Double points" (applies here, as both are true).  
  2. **Condition 2**: `d` → "Free shipping" (subtotal <200, so false).  
  3. **Condition 3**: `f` → "CNY 20 off" (Saturday, but overridden by Condition 1).  

- **Conclusion**:  
  When `a` and `b` are true, "Double points" is applied **before** evaluating other conditions. The presence of `f` (Saturday) does not trigger "CNY 20 off" if an earlier condition is met.  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to labels (e.g., whether `f` maps to "CNY 20 off" or another label) remains unconfirmed.  
  - The default label ("No promotion") is not triggered here due to Condition 1.  

**Future Guidance**:  
Prioritize `a AND b` for "Double points" in first-time Member orders, even if other conditions (e.g., weekend) are also true.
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