<trajectory_skill id="H04">


**Skill for Instance H04:**  
When the order is the customer's first (a=**true**), but membership is "Regular customer" (b=**false**), subtotal is <CNY 200 (d=**false**), no store-brand items (e=**false**), and placed on a weekday (f=**false**), **no promotion** applies. This confirms the default rule is triggered when all three conditions are false.  

**Unresolved Alternatives:**  
The specific conditions (e.g., which facts compose the three conditions) are not fully determined here. For example, the conditions could involve combinations like (a AND b), (c AND d), (e OR f), but this example only confirms that **none** of the three conditions were met. Other scenarios (e.g., a different combination of facts) might still apply in future cases.  

**Instance-Specific Guidance:**  
If a=**true**, c=**true**, and other facts are false, prioritize checking whether the conditions include (a AND b), (c AND d), or (e OR f). If all are false, default to **"No promotion"**.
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