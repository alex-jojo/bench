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

<trajectory_skill id="H15">


**Skill for Instance H15:**  
If the order was placed via the app **AND** the subtotal is ≥CNY200 (facts **c** and **d**), then "Free shipping" applies. This overrides the default "No promotion" because the conditions are met, even though the customer is not a member (**b** is false) and lacks store-brand items (**e** is false).  

**Unresolved Alternatives:**  
- The order also meets **a** (first order) and **f** (weekend), which might trigger "Double points" if those facts were prioritized in the conditions. However, the feedback confirms the correct label is not "No promotion," so at least one condition must be true.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **c** (app) and **d** (subtotal ≥200) first, as they are satisfied here. Avoid assuming "No promotion" when other conditions are met, even if membership (**b**) or store-brand items (**e**) are absent.  

**Supporting Trajectory ID:** H15 (feedback confirms "No promotion" is incorrect).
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