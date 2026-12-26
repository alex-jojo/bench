<trajectory_skill id="H02">


**Skill for Instance H02**  
If the customer is a **Member** (b) **and** the order was placed on **Saturday/Sunday** (f), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H02 confirms that **b (Member)** and **f (Saturday)** being true triggers **"Free shipping"**.  
- Other facts (a, c, d, e) are false here, so they do not override this condition.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm if **"Free shipping"** is the only promotion for this condition or if other combinations (e.g., **d + e**) might also trigger it.  
- The order channel (**Website**, not app) and low subtotal (**< CNY 200**) are not relevant here but could matter in other cases.  

**Instance-Specific Guidance:**  
Prioritize **b AND f** as the first condition to check for **"Free shipping"**. If false, evaluate subsequent conditions using the remaining facts.
</trajectory_skill>

<trajectory_skill id="H11">


**Provisional Skill for Instance H11**  
- **Observation**: The order was placed on **Saturday** (f = true), and the correct promotion was **Free shipping**.  
- **Inferred Rule**: If the order day is **Saturday or Sunday** (f), the promotion is **Free shipping**, regardless of other factors (e.g., subtotal, brand, or membership).  
- **Untested Possibilities**: The promotion might also apply if the order includes a store-brand item (e), but this case confirms that **f alone** is sufficient.  
- **Evidence Rules Out**: The promotion does **not** depend on a prior order count (a), membership status (b), or subtotal (d) in this instance.  
- **Supporting Trajectory**: H11 (order_day = Saturday, submitted "Free shipping" correctly).  

**Guidance for Future Cases**:  
- **Apply "Free shipping"** if the order day is Saturday or Sunday (f = true).  
- **Alternative**: If e (store-brand item) is true, "Free shipping" may also apply, but this case confirms f is sufficient.  
- **Unresolved**: Whether e or f is prioritized in overlapping scenarios (e.g., both e and f true).
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Instance H15**  
If the customer is a **Member** (b) **AND** the merchandise subtotal is ≥ CNY 200 (d), apply **Free shipping**.  

**Observations from H15**:  
- **b (Member)** and **d (subtotal ≥ 200)** are true → triggers "Free shipping" (confirmed correct).  
- Other facts (e.g., **e** [store-brand item] or **a** [first order]) are irrelevant here, as they belong to other conditions.  

**Unresolved Alternatives**:  
- Could **e** (store-brand item) or **f** (weekend) be part of another condition? Not tested here, but **e** is true in H15 but not used for the correct label.  
- **Default** remains untested unless all conditions fail.  

**Future Guidance**:  
Prioritize checking **b AND d** first for "Free shipping." If false, evaluate other combinations (e.g., **d AND e** for "CNY 20 off" or **c AND f** for "Double points"). Use default only if all conditions fail.  

**Cited Trajectory**: H15 (correctly applied "Free shipping" via b AND d).
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16:**

- **Observations:**  
  - The customer's first order (a = true), placed via app (c = true), includes a store-brand item (e = true), and was placed on Saturday (f = true).  
  - Membership status is "Regular customer" (b = false), and subtotal is < CNY 200 (d = false).  

- **Inference:**  
  The correct promotion is not "No promotion" (as feedback confirms). Since a, c, e, and f are true, **at least one of the three conditions must apply**. The conditions likely involve combinations of these facts (e.g., a + c, e + f, or others). The evidence **rules out** the default "No promotion" here.  

- **Unresolved Alternatives:**  
  - The exact promotion depends on the order of the three conditions (e.g., whether a + c triggers "Double points," e + f triggers "Free shipping," or another combination).  
  - The false facts (b and d) are irrelevant to this case.  

- **Guidance for Future Cases:**  
  If a = true, c = true, e = true, and f = true, **always prioritize checking promotions tied to these facts** (e.g., first-order + app, weekend + store-brand item). Do not default to "No promotion" without evaluating all conditions.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill for Instance H17:**

- **Observations:**  
  - `a` (first order) is **true**.  
  - `d` (subtotal ≥ CNY 200) is **true**.  
  - `f` (weekend order) is **true**.  
  - `b` (Member), `c` (app), and `e` (store-brand item) are **false**.  

- **Untested Possibility:**  
  The promotion "Free shipping" might require a combination of facts not met here (e.g., `e` or `c`).  

- **Evidence Rules Out:**  
  The submission "Free shipping" is incorrect because the conditions for that promotion likely involve unmet facts (e.g., store-brand items or app usage).  

- **Provisional Skill:**  
  If a customer has their **first order** (`a`), spends **≥ CNY 200** (`d`), and orders on a **weekend** (`f`), the promotion is **not "Free shipping"**. Prioritize conditions involving `a`, `d`, and `f` for alternatives like **"CNY 20 off"** or **"Double points"**.  

- **Unresolved Alternatives:**  
  The exact mapping of conditions to promotions for `a`, `d`, and `f` remains ambiguous. Test if these facts align with "CNY 20 off" or "Double points" in future cases.  

**Trajectory IDs:** H17.
</trajectory_skill>