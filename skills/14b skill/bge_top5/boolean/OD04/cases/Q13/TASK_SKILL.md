<trajectory_skill id="H09">


```markdown
**Skill for Instance H09:**

If the customer is a **Member** and the order was placed on a **Saturday or Sunday**, the promotion is **"Free shipping"**. This overrides other conditions, including the **CNY 20 off** promotion (which applies only if the subtotal ≥200 and no store-brand item is present). 

**Observations:**
- The order meets **b** (Member) and **f** (Saturday), triggering **Free shipping**.
- The submitted **"CNY 20 off"** is incorrect because the **third condition** (b AND f) takes precedence over the **second condition** (d AND NOT e).

**Unresolved Alternative:**  
If the **third condition** (b AND f) were not present, the **second condition** (d AND NOT e) would apply, yielding **CNY 20 off**. However, the feedback confirms that **Free shipping** is the correct label here.
```
</trajectory_skill>

<trajectory_skill id="H10">


**Skill:**  
When a customer is a **Member** (b) and placed the order via the **App** (c), this combination triggers a promotion (e.g., "Double points" or "CNY 20 off"). Even if other facts (e.g., store-brand item or weekend order) are true, the first applicable condition takes precedence. The default "No promotion" is only valid if **none** of the three conditions are met.  

**Observations from H10:**  
- **b (Member)** and **c (App)** are true → Likely triggers a promotion (e.g., "Double points").  
- **e (store-brand)** and **f (Saturday)** are also true, but the first condition (b AND c) would override.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition corresponds to "Double points") is unclear.  
- It’s possible that "Free shipping" or "CNY 20 off" applies if the conditions involve **e AND f** or **d (subtotal ≥ 200)**, but **d is false** here.  

**Guidance:**  
Prioritize checking **b AND c** first, as they are true in this case. Avoid defaulting to "No promotion" unless all three conditions are explicitly false.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:**  
This observation confirms that the default "No promotion" is incorrect. The customer is a first-time order (a), a Member (b), and purchased a store-brand item (e). These facts suggest that a promotion condition combining **a AND b AND e** (e.g., "Double points") may apply. However, the order was placed via Website (c is false), subtotal < CNY 200 (d is false), and weekend (f is true) could also trigger other conditions. Since the correct promotion is unknown, future cases should prioritize testing combinations of **a, b, e** or **f** against the label options.  

**Unresolved alternatives:**  
- The promotion might be "Double points" (a, b, e) or "Free shipping" (f).  
- The conditions for "CNY 20 off" (e.g., d or f) are untested here.  
**Cited trajectory:** H11.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance H18**  
- **Observations**:  
  - `a` (first order) is **true** (prior orders = 0).  
  - `b` (membership = "Member") is **false** (status = "Regular customer").  
  - `c` (placed via app) is **false** (channel = "Website").  
  - `d` (subtotal ≥ CNY 200) is **false** (subtotal = CNY 86).  
  - `e` (store-brand item) is **false** (brands = "Third-party only").  
  - `f` (weekend order) is **false** (day = "Wednesday").  

- **Condition Evaluation**:  
  - **Condition 1**: Likely requires `a AND c AND d` → **false** (fails on `c` and `d`).  
  - **Condition 2**: Likely requires `e OR f` → **false** (both `e` and `f` are false).  
  - **Condition 3**: Likely requires `b OR d` → **false** (both `b` and `d` are false).  
  - **Default**: "No promotion" applies.  

- **Conclusion**:  
  The submitted label "Free shipping" is invalid. None of the conditions are met, so the correct label is **"No promotion"**.  

- **Unresolved Alternatives**:  
  - The exact logic of the three conditions is unclear, but they must collectively use all six facts.  
  - Future cases should prioritize checking if any condition includes `a` (first order) with other facts like `c` or `d`.  

**Instance-Specific Guidance**:  
If an order is the customer’s first (`a`), has no store-brand items (`e`), and lacks sufficient subtotal (`d`), default to "No promotion" unless a condition explicitly includes `a` with other untested facts.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20:**

- **Observations:** This order is the customer's first (a), placed via app (c), includes a store-brand item (e), and was placed on a weekend (f). Membership status is "Regular customer" (b is false), and subtotal is below CNY 200 (d is false).  
- **Supported Rule:** When **a (first order)**, **c (app)**, and **e (store-brand item)** are all true, the promotion "Free shipping" applies.  
- **Unresolved Alternatives:** Other combinations (e.g., involving f or d) are untested. For example, if the condition had required **f (weekend)** or **d (subtotal ≥ 200)**, this might not have triggered "Free shipping."  
- **Instance-Specific Guidance:** Prioritize conditions involving **a**, **c**, and **e** for "Free shipping" when all are true. Avoid assuming weekend (f) or membership (b) influence in this case.  

**Cited Trajectory ID:** H20 (correct submission: "Free shipping").
</trajectory_skill>