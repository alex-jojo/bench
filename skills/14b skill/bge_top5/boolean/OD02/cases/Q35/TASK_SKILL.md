<trajectory_skill id="H06">


**Skill for Instance H06**  
If the customer is a first-time order (a) **and** a member (b), then "Double points" is applied.  

**Observations from H06**:  
- `a` (first order) and `b` (member) are both true.  
- `c` (app order) is false (website), `d` (subtotal ≥ 200) is false (86 CNY), `e` (store-brand item) is false (third-party only), and `f` (weekend) is true (Saturday).  

**Untested possibilities**:  
- Whether other combinations (e.g., `f` alone or with other facts) could also trigger "Double points" in other cases.  

**Evidence rules out**:  
- Conditions relying on `c`, `d`, or `e` being true, as they are false here.  

**Guidance for future cases**:  
Prioritize checking if `a` and `b` are both true first, as this combination directly maps to "Double points" in this instance. If not, evaluate other conditions involving `f`, `d`, or `c` in order.
</trajectory_skill>

<trajectory_skill id="H07">


**Skill:**  
For orders with `prior_completed_orders = 0` (a) and `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (d), the promotion is **"CNY 20 off"**. This overrides other potential conditions (e.g., membership/app usage for "Double points" or store-brand/weekend for "Free shipping").  

**Observations from H07:**  
- a (first order) and d (subtotal ≥ 200) are **true**, triggering "CNY 20 off".  
- e (store-brand item) and f (weekend) are **false**, ruling out "Free shipping".  
- b (member) and c (app) are **true**, but their condition (likely "Double points") is **not evaluated** because earlier conditions took precedence.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether "a AND d" is prioritized over "b AND c") is unclear.  
- No evidence yet confirms if "Double points" applies to members using the app.  

**Instance-Specific Guidance:**  
Always check if `a AND d` applies first (for "CNY 20 off"), as it is explicitly met here. Avoid assuming "Free shipping" unless e or f is true.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill Induction:**

- **Observations:**  
  This order has a subtotal < CNY 200 (d false), was placed via **Website** (c false), includes a store-brand item (e true), and was placed on **Saturday** (f true). The customer is a **Member** (b true) and has **zero prior orders** (a true). The correct label is **"No promotion"**, indicating none of the three conditions were triggered.

- **Unconfirmed Possibilities:**  
  The conditions could involve combinations like **(c AND d)**, **(e AND f)**, or **(a AND b)**, but these are **not sufficient** to trigger a promotion in this case. For example, **(e AND f)** is true (store-brand item + weekend), but it does not override the default. Similarly, **(a AND b)** (first order + member) is true but does not apply here.

- **Confirmed Exclusions:**  
  The conditions **do not** include **(c OR d)** (app or subtotal ≥ 200), **(e OR f)** (store-brand item or weekend), or **(a AND b)** (first order + member) as standalone triggers. If they did, this order would have triggered a promotion, contradicting the feedback.

- **Instance-Specific Guidance:**  
  When **c (Website)** and **d (subtotal < 200)** are false, and **e (store-brand item)** and **f (weekend)** are true, **no promotion** applies unless additional facts (e.g., **c** or **d**) are present. This suggests promotions require **app usage** or **higher subtotal** to activate, even if other conditions are met.

- **Unresolved Alternatives:**  
  Other condition structures (e.g., **(a AND e)** or **(b AND f)**) might explain this outcome, but they are not confirmed due to insufficient data. The feedback only rules out the submitted label, not all possibilities.
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13:**

- **Observations:**  
  - The order was placed via **App** (c) and on a **Saturday** (f).  
  - The merchandise subtotal is **≥ CNY 200** (d), but **no store-brand item** is included (e = false).  
  - The customer is a **Member** (b) with **zero prior orders** (a).  

- **Condition Analysis:**  
  - **Condition 1:** Likely `a AND b` (first order + member) → "Double points" (untested here).  
  - **Condition 2:** Likely `d AND e` (subtotal ≥200 + store-brand) → "CNY 20 off" (e is false, so this condition fails).  
  - **Condition 3:** Likely `c AND f` (App + weekend) → "Free shipping" (both true, so this applies).  

- **Conclusion:**  
  The correct promotion is **"Free shipping"** (Condition 3). The user’s submission of "CNY 20 off" was incorrect because **Condition 2** (d AND e) is invalid (e is false).  

- **Unresolved Alternative:**  
  If the promotion rules prioritize `d` (subtotal ≥200) over `c AND f`, the answer might differ, but this case confirms `c AND f` takes precedence when valid.  

**Guidance for Future Cases:**  
Check for **App + weekend** (c AND f) first, as it applies here. Avoid assuming "CNY 20 off" unless both `d` and `e` are true.
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill for Instance H14:**

- **Observations:**  
  - The order includes a store-brand item (**e = true**) and has a merchandise subtotal ≥ CNY 200 (**d = true**).  
  - The order was placed on Saturday (**f = true**), but the order channel was "Website" (**c = false**) and membership status is "Regular customer" (**b = false**).  

- **Condition Mapping:**  
  - The correct label **"Double points"** was applied. This aligns with a condition requiring **d AND e** (subtotal ≥ 200 **and** store-brand item).  
  - Other conditions (e.g., **f AND c** for "CNY 20 off" or **b** for "Free shipping") are **not met** due to **c = false** and **b = false**.  

- **Unresolved Alternatives:**  
  - The exact structure of the three ordered conditions is not fully confirmed, but **d AND e** is strongly supported by this case.  
  - Alternative explanations (e.g., **e OR f** triggering "Double points") are not ruled out but lack evidence here.  

**Guidance for Future Cases:**  
If an order includes a store-brand item (**e**) and has a subtotal ≥ CNY 200 (**d**), apply **"Double points"**. Verify other conditions only if **d AND e** are false.  

**Cited Trajectory:** H14.
</trajectory_skill>