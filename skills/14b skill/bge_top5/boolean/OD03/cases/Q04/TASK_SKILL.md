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

<trajectory_skill id="H04">


**Provisional Skill for Instance H04**  
If the order was placed through the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**. This overrides other conditions, as seen in this case where the submitted "Double points" was incorrect.  

**Evidence**:  
- The order was placed via the app (`c = true`).  
- Subtotal is CNY 218 (`d = true`).  
- These facts likely trigger the first condition, assigning **"Free shipping"** instead of "Double points".  

**Unresolved Alternatives**:  
- The exact structure of the three ordered conditions remains unknown. Other combinations (e.g., `a AND e` for "Double points") could also apply but were ruled out by the feedback.  
- The role of `f` (Saturday order) and `e` (store-brand item) in other conditions is untested here.  

**Guidance for Future Cases**:  
Prioritize checking if `c AND d` (app + subtotal ≥ CNY 200) applies first, as this likely maps to "Free shipping". If not, evaluate other conditions involving `a`, `e`, or `f`.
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

<trajectory_skill id="H18">


**Skill Induction**  
From this instance, we observe that the customer had **a = true** (first order), **c = true** (app), **d = true** (subtotal ≥200), **e = true** (store-brand item), **b = false** (non-member), and **f = false** (not weekend). The correct label was **"No promotion"**, indicating all three conditions were false.  

This implies the conditions likely required combinations of **b** (membership) or **f** (weekend) to trigger promotions. Since **b** and **f** were false, and the other facts (**a, c, d, e**) were true but not sufficient to satisfy any condition, the default applied.  

**Unresolved Alternatives**:  
- The conditions could involve **b** or **f** in conjunction with other facts (e.g., "b AND d" or "f OR e").  
- The order of conditions matters; if a condition like **"c AND d"** (true here) were first, it would override the default. However, the feedback confirms the default was used, ruling out such a condition.  

**Guidance for Future Cases**:  
- If **b** (membership) or **f** (weekend) is true, prioritize checking conditions involving them.  
- If **a, c, d, e** are true but **b/f** are false, the default **"No promotion"** is likely unless conditions explicitly exclude **b/f**.  

**Example Skill**:  
> **If the order includes a store-brand item (e) and uses the app (c) with subtotal ≥200 (d), but the customer is not a member (b = false) and placed the order on a weekday (f = false), apply the default "No promotion".**
</trajectory_skill>