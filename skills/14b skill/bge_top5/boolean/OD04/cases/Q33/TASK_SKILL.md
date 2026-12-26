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

<trajectory_skill id="H17">


**Skill:**  
For this instance, the three conditions are likely:  
1. **a AND b** (First order and membership is "Member")  
2. **c AND e** (App order and includes store-brand item)  
3. **d AND f** (Subtotal ≥ CNY 200 and weekend order)  

**Observations from H17:**  
- **a** is true (prior orders = 0), but **b** is false (membership is "Regular customer"), so **Condition 1 is false**.  
- **c** is true (app order), but **e** is false (third-party brands), so **Condition 2 is false**.  
- **d** is true (subtotal = 218 CNY), but **f** is false (Wednesday), so **Condition 3 is false**.  

**Conclusion:**  
All three conditions are false, so the default **"No promotion"** applies. This suggests the conditions are structured as above. Unresolved alternatives include other combinations of facts, but this configuration aligns with the feedback.  

**Instance-specific guidance:**  
- If **a AND b** is true, apply the first promotion.  
- If **c AND e** is true, apply the second promotion.  
- If **d AND f** is true, apply the third promotion.  
- Otherwise, use **"No promotion"**.  

**Trajectory ID:** H17
</trajectory_skill>

<trajectory_skill id="H20">


**Skill for Instance H20:**

- **Observations:** This order is the customer's first (a), placed via app (c), includes a store-brand item (e), and was placed on a weekend (f). Membership status is "Regular customer" (b is false), and subtotal is below CNY 200 (d is false).  
- **Supported Rule:** When **a (first order)**, **c (app)**, and **e (store-brand item)** are all true, the promotion "Free shipping" applies.  
- **Unresolved Alternatives:** Other combinations (e.g., involving f or d) are untested. For example, if the condition had required **f (weekend)** or **d (subtotal ≥ 200)**, this might not have triggered "Free shipping."  
- **Instance-Specific Guidance:** Prioritize conditions involving **a**, **c**, and **e** for "Free shipping" when all are true. Avoid assuming weekend (f) or membership (b) influence in this case.  

**Cited Trajectory ID:** H20 (correct submission: "Free shipping").
</trajectory_skill>