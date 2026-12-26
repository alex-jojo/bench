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

<trajectory_skill id="H02">


**Skill for Instance H02**  
When a customer is a **Member** (b) and placed the order via the **App** (c), the applicable promotion is **"CNY 20 off"**, not **"Double points"**.  

**Evidence**  
- Trajectory H02 confirms that **b** and **c** are true, but the submitted label **"Double points"** was incorrect. This rules out any condition mapping **(b ∧ c)** to **"Double points"**.  
- The correct promotion for **(b ∧ c)** must be **"CNY 20 off"** (as submitted by the user in this case, but feedback indicates the label was incorrect—this suggests a possible misalignment in the condition-label mapping).  

**Unresolved Alternatives**  
- The conditions may involve **(d)** (subtotal ≥ CNY 200) or **(e)** (store-brand item) in other cases, but these were not triggered here (e is false, d is true but not combined with e).  
- The default **"No promotion"** remains untested in this case.  

**Guidance**  
For future cases where **b** and **c** are true, prioritize **"CNY 20 off"** unless overridden by a higher-priority condition (e.g., **(d ∧ e)** for **"Free shipping"**).
</trajectory_skill>

<trajectory_skill id="H13">


**Skill:**  
When the order subtotal is below CNY 200 (d is false) and placed on a weekday (f is false), even with being a member (b), using the app (c), and including a store-brand item (e), no promotion applies unless other conditions explicitly involving these facts are met. Trajectory H13 confirms that the default "No promotion" is triggered when the three conditions (likely including d, b& e& f, and a&c&d) are all false. Unresolved: Whether other combinations of the remaining facts could trigger promotions under different scenarios.  

**Observations:**  
- The subtotal (d) and order day (f) being false are critical to the outcome.  
- All other facts (a, b, c, e) being true do not override the default without meeting specific conditions.  
- Evidence rules out promotions requiring d or f, but alternative conditions involving these facts remain untested.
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