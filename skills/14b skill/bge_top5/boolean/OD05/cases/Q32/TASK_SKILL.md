<trajectory_skill id="H05">


**Skill for Instance H05**  
If the order subtotal is ≥ CNY 200 **and** placed on a weekend (Saturday/Sunday), apply **"Free shipping"**.  

**Observations:**  
- Trajectory H05 confirms that **d (subtotal ≥200)** and **f (weekend order)** together trigger "Free shipping" (correct submission).  
- Other facts (a, b, c, e) are not part of this condition but may map to other promotions (e.g., "CNY 20 off" for first-order members, "Double points" for app orders or store-brand items).  

**Unresolved Alternatives:**  
- No evidence yet confirms whether "Free shipping" requires **only** weekend placement or if other factors (e.g., membership, channel) could override it.  
- The exact priority of conditions (e.g., whether "weekend + subtotal" takes precedence over "member + first order") remains untested in this instance.  

**Future Guidance:**  
Check for **d AND f** first. If true, apply "Free shipping". Otherwise, evaluate other conditions.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill for Instance H08**  
When the order is placed via **App** (c) **and** on a **weekend** (f), the promotion is **"CNY 20 off"**, not "Double points".  

**Observations:**  
- **Trajectory H08** confirms:  
  - `order_channel = "App"` (c is true)  
  - `order_day = "Saturday"` (f is true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 86` (d is false)  
  - `product_brands = "Third-party brands only"` (e is false)  
  - `prior_completed_orders = 0` (a is true)  
  - `membership_status = "Member"` (b is true)  

**Condition Evaluation:**  
1. **Condition 1** (c AND f): **True** → Triggers **"CNY 20 off"**.  
   - Overrides other conditions.  
2. **Condition 2** (a AND b): **True** but **not evaluated** due to Condition 1.  
3. **Condition 3** (d OR e): **False**.  

**Unresolved Alternatives:**  
- The mapping of "Double points" to (a AND b) is **not confirmed** here, as the correct label is determined by Condition 1.  
- Future cases must prioritize **Condition 1 (c AND f)** over other conditions when both are true.  

**Instance-Specific Guidance:**  
- **Always check** if `order_channel = "App"` and `order_day = Saturday/Sunday` first. If true, apply **"CNY 20 off"** immediately.  
- Do **not** assume "Double points" applies to first-time members (a AND b) unless Condition 1 is explicitly false.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14:**

- **Observations:**  
  - The order qualifies for **fact d** (subtotal ≥ CNY 200) and **fact e** (includes store-brand item).  
  - The customer is a **Member** (**fact b**), but the order was placed via **Website** (**fact c** is false).  
  - The order was placed on **Wednesday** (**fact f** is false).  

- **Condition Analysis:**  
  - The submitted label **"Double points"** is incorrect. This suggests that **Condition 1** (likely involving **a** and **b**) does not apply here.  
  - **Condition 2** (e.g., **d** and **e**) might trigger **"Free shipping"** (as subtotal ≥ 200 and store-brand item present).  
  - **Condition 3** (e.g., **b** and **c**) is invalid because **c** is false.  

- **Unresolved Alternatives:**  
  - The **default** promotion ("No promotion") is only used if all three conditions are false.  
  - **"CNY 20 off"** could apply if **d** and **f** are true (but **f** is false here).  

- **Instance-Specific Guidance:**  
  Prioritize **"Free shipping"** if **d** and **e** are true, unless another condition overrides it. Avoid assuming **"Double points"** applies without **c** (app channel).  

**Supporting Trajectory ID:** H14.
</trajectory_skill>

<trajectory_skill id="H15">


**Skill for Future Cases:**

- **Observations from H15:**  
  The customer is a **Member** (b), placed the order via **App** (c), and has a **merchandise subtotal ≥ CNY 200** (d). However, the order includes **third-party brands only** (e is false) and was placed on **Saturday** (f is true). The submitted label **"CNY 20 off"** was incorrect.  

- **Key Inference:**  
  The first condition likely prioritizes **(b AND c)** (Membership + App) over **(a AND d)** (First order + Subtotal ≥ 200). This implies **"Double points"** (not "CNY 20 off") is the correct promotion when **(b AND c)** is true.  

- **Unresolved Alternatives:**  
  - It’s unclear if **(d)** alone (Subtotal ≥ 200) maps to **"Free shipping"** or **"CNY 20 off"**.  
  - The role of **(f)** (Weekend) is untested here, as **(e)** (Store-brand item) was false.  

- **Instance-Specific Guidance:**  
  Prioritize **(b AND c)** → **"Double points"** if true. If false, evaluate **(a AND d)** → **"CNY 20 off"** or **(d)** → **"Free shipping"**.  

**Cite:** H15 confirms **(b AND c)** overrides **(a AND d)** in promotion selection.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Future Cases

**Observation**: When a customer is a *Member* (b) and the merchandise subtotal is ≥ CNY 200 (d), the promotion applied is **"Double points"**, not **"CNY 20 off"**. This contradicts the incorrect submission in **H17**, where "CNY 20 off" was chosen but ruled out.

**Supporting Evidence**:  
- **H17** input confirms:  
  - `membership_status: "Member"` (b = true)  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping: 218` (d = true)  
  - `order_channel: "App"` (c = true)  
  - `product_brands: "Third-party brands only"` (e = false)  
  - `order_day: "Wednesday"` (f = false)  
  - `prior_completed_orders: 2` (a = false)  

- The conditions must use **each fact exactly once** across the three conditions.  
- If **Condition 1** is `(b AND d)` (Member + subtotal ≥ 200), it is **true** in H17 and would map to **"Double points"**.  
- The user’s submission of **"CNY 20 off"** was incorrect, confirming that **Condition 1** does not map to that label.  

**Unresolved Alternatives**:  
- Other conditions (e.g., `c AND d` for "Free shipping") are not tested in H17 and remain plausible in other cases.  
- The exact mapping of conditions to labels is not fully determined by H17 alone.  

**Guidance**:  
- Prioritize **(b AND d)** as a high-priority condition for "Double points" when applicable.  
- Avoid assuming "CNY 20 off" applies to Member + subtotal ≥ 200 without further validation.
</trajectory_skill>