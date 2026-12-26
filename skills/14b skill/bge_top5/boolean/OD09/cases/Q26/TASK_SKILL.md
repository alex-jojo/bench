<trajectory_skill id="H01">


**Skill for Future Cases:**

- **Observations:** In this instance, the customer is a Member (b), placed the order via the app (c), and has a subtotal ≥ CNY 200 (d) with a store-brand item (e) on a Saturday (f). The first condition (b AND c) is true, triggering "Double points" before other conditions are evaluated.  
- **Untested Possibility:** The exact structure of the three conditions is not fully confirmed, but the feedback rules out "CNY 20 off" as the correct label here.  
- **Evidence Rules Out:** The submission "CNY 20 off" is invalid because the earlier condition (b AND c) was true, overriding it.  
- **Unresolved Alternatives:** Without explicit condition definitions, alternative mappings (e.g., d AND e → "CNY 20 off") remain possible, but the feedback confirms "Double points" is correct here.  

**Instance-Specific Guidance:** Prioritize conditions that combine membership (b) and app usage (c) first, as they trigger "Double points" in this case.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill for Instance H11**  
If the customer is a **Member** (b) and the **merchandise subtotal is ≥ CNY 200** (d), then **"Double points"** applies.  

**Observations from H11**:  
- **b (Member)** is true.  
- **d (subtotal ≥ 200)** is true (218 CNY).  
- Other facts (a, c, e, f) are false.  

**Untested possibilities**:  
- Whether **"Double points"** could also apply under other combinations (e.g., with **a** or **f**).  
- Whether **"CNY 20 off"** or **"Free shipping"** might apply under different conditions not tested here.  

**Evidence rules out**:  
- **"No promotion"** (since b and d are true, triggering a promotion).  
- **"Free shipping"** or **"CNY 20 off"** unless their conditions (not tested here) are met.  

**Instance-specific guidance**:  
Prioritize **b AND d** for **"Double points"**. Verify if other promotions require **e** (store-brand item) or **f** (weekend order).
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for Instance H13**  
If the customer is a first-time order (a), a member (b), and placed the order on a weekend (f), then apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms this rule: `a` (prior orders = 0), `b` (Member), and `f` (Saturday) triggered "CNY 20 off".  
- Other facts (`c`, `d`, `e`) are irrelevant here (e.g., `d` is false, `e` is true but not part of this condition).  

**Unresolved Alternatives:**  
- The exact condition structure (e.g., whether `a AND b AND f` is the first condition) is inferred from this single case. Other combinations (e.g., `b AND e AND f`) remain untested.  
- No evidence yet links `e` (store-brand item) to promotions in this instance.  

**Instance-Specific Guidance:**  
Prioritize checking `a`, `b`, and `f` first for "CNY 20 off" in future cases. If all three are true, apply this promotion.
</trajectory_skill>

<trajectory_skill id="H14">


**Skill for Instance H14**  
If the customer is a **Member** (`b`) **and** the merchandise subtotal is **≥ CNY 200** (`d`), apply **"CNY 20 off"**.  

- **Supported by**: Trajectory H14 (facts `b` and `d` were true, and "CNY 20 off" was confirmed correct).  
- **Untested possibilities**: Whether `e` (store-brand item) or `f` (weekend order) could trigger "Free shipping" in other cases (e.g., if `b` and `d` were false).  
- **Ruled out**: Conditions relying on `a` (prior orders) or `c` (app channel) are irrelevant here, as they were false.  
- **Future guidance**: Prioritize checking `b` and `d` first. If both are true, apply "CNY 20 off" regardless of other facts.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
If the customer is a **Member**, placed the order via the **App**, and the order was on a **Saturday/Sunday**, apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory **H18** confirms that **b (Member)**, **c (App)**, and **f (Saturday)** being true triggers **"CNY 20 off"**.  
- The **merchandise subtotal (d)** and **first-order status (a)** were also true but did not override this condition.  
- **e (store-brand item)** was false, so it did not affect the outcome.  

**Unresolved Alternatives:**  
- It is unclear whether **"CNY 20 off"** depends on **d (subtotal ≥ CNY 200)** or if other combinations (e.g., **a + d**) could also trigger it.  
- The role of **a (first order)** and **d (subtotal)** in other conditions remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking for **b + c + f** first, as this combination was confirmed to apply **"CNY 20 off"** in this case.
</trajectory_skill>