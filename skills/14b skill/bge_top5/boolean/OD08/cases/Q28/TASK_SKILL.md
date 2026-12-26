<trajectory_skill id="H01">


**Skill for Instance H01:**

- **Observations:**  
  - `c` (App order) and `e` (store-brand item) are **true**.  
  - `a` (first order) is **false** (prior orders = 2).  
  - `b` (Member) is **false** (status = "Regular customer").  
  - `d` (subtotal ≥ 200 CNY) is **false** (86 CNY).  
  - `f` (weekend order) is **false** (order on Wednesday).  

- **Condition Mapping:**  
  The correct label **"CNY 20 off"** applies to a condition requiring **`c AND e`** (App + store-brand item). This combination is **true** in this case, triggering the promotion.  

- **Unresolved Alternatives:**  
  - Other conditions (e.g., `d` or `f`) are **not tested** here due to their falsity.  
  - No evidence rules out a condition involving `b` (Member status) or `a` (first order), but these facts are **false** in this case.  

**Future Guidance:**  
If an order is placed via the **App** and includes a **store-brand item**, apply **"CNY 20 off"**. Default to **"No promotion"** if none of the conditions are met.
</trajectory_skill>

<trajectory_skill id="H06">


**Provisional Skill for Instance H06**  
If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item, apply "Free shipping".  

**Evidence**:  
- Trajectory H06 confirms this combination (d: 218 CNY subtotal, e: store-brand item) triggers "Free shipping".  
- Other facts (e.g., order day = Saturday, membership status = Regular customer) are irrelevant here, as the first applicable condition (d AND e) was met.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., d AND f) also trigger "Free shipping"? Not ruled out, but this instance supports d AND e as a valid trigger.  
- The default "No promotion" remains possible for cases where none of the three conditions are met.  

**Instance-Specific Guidance**:  
Prioritize checking (d AND e) first. If true, apply "Free shipping". Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If an order includes a store-brand item (e) **and/or** was placed on a weekend (f), the promotion is **Free shipping**. This overrides other conditions.  

**Observations from H12:**  
- e (store-brand item) = **True**  
- f (weekend order) = **True**  
- a (first order) = **False** (prior orders = 2)  
- b (membership = "Member") = **False** (status = "Regular customer")  
- c (app channel) = **False** (channel = "Website")  
- d (subtotal ≥ CNY 200) = **False** (subtotal = CNY 86)  

**Conclusion:**  
Conditions involving **e OR f** (e.g., "e OR f → Free shipping") would apply here, making **"Free shipping"** the correct label. The submitted **"Double points"** was incorrect.  

**Unresolved Alternatives:**  
- The exact logical structure of the three conditions is unknown, but **e/f** are strong indicators of **Free shipping**.  
- Other conditions (e.g., involving a, b, c, d) are ruled out by the facts.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill:**  
If the order was placed on a weekend (Saturday/Sunday), the promotion is **"Free shipping"**, regardless of membership or order channel. This overrides other conditions like first-time membership or app usage.  

**Observations from H15:**  
- `f` (Saturday) is **true**, triggering the first condition.  
- `a` and `b` (first order + Member) are also true, but the **order of conditions** prioritizes weekend placement.  

**Unresolved Alternatives:**  
- The exact conditions' order is not explicitly defined in the task, but feedback implies weekend placement (`f`) takes precedence over membership (`b`) or first-order status (`a`).  
- Other promotions (e.g., "CNY 20 off" for subtotal ≥ CNY 200) are not applicable here due to low subtotal (CNY 86).  

**Future Guidance:**  
Always check for weekend placement (`f`) first, as it directly maps to **"Free shipping"** in this instance. If false, evaluate membership and first-order status next.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20:**
- **Observations:** The order is the customer's first (a), the customer is a "Member" (b), includes a store-brand item (e), and was placed on a Saturday (f). The subtotal is below CNY 200 (d false), and the order was placed via the website (c false).  
- **Untested Possibilities:** The promotion might depend on combinations like (a AND b) or (e AND f), but these are not confirmed.  
- **Evidence Rules Out:** Free shipping is incorrect here, likely because the subtotal (d) or order channel (c) conditions are unmet.  
- **Future Guidance:** If the promotion requires a subtotal ≥ CNY 200 (d) or app placement (c), these are not satisfied. Check if (a AND b) or (e AND f) map to other promotions like "Double points" or "CNY 20 off."  
- **Unresolved Alternatives:** The default "No promotion" remains possible if none of the three conditions apply.  

**Cite:** Trajectory H20 confirms a, b, e, f are true but rules out "Free shipping."
</trajectory_skill>