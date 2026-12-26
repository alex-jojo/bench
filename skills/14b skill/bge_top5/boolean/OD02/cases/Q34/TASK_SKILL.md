<trajectory_skill id="H05">


**Skill for Instance H05:**

- **Observations:**  
  - Fact `d` (merchandise subtotal ≥ CNY 200) is **true**.  
  - Facts `a`, `b`, `c`, `e`, `f` are **false**.  
  - Only one fact (`d`) is true, so the promotion must be tied to `d`.  

- **Inference:**  
  The correct label is **not** "No promotion" (default), as feedback confirms. Since `d` is the only true fact, the first condition (which must use `d`) applies. Common promotions tied to order amount (e.g., **Free shipping** for subtotal ≥ CNY 200) are more likely than discounts (e.g., **CNY 20 off**) for non-members.  

- **Unresolved Alternatives:**  
  Without explicit conditions, we cannot rule out `d` mapping to **"CNY 20 off"**. However, **"Free shipping"** is the most plausible option given typical retail logic.  

- **Guidance for Future Cases:**  
  If `d` is true and no other facts apply, prioritize **"Free shipping"** unless evidence contradicts it. Verify if `d` maps to a discount or shipping promotion in the task’s condition definitions.  

**Label:** `Free shipping` (based on `d` being true).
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

<trajectory_skill id="H09">


**Skill:**  
When an order is placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion is **"Double points"**.  

**Observations from H09:**  
- **c** (app) and **d** (subtotal ≥ 200) are true → triggers "Double points".  
- **e** (store-brand item) is true but irrelevant here, as the first condition (c + d) is satisfied.  
- **a** (prior orders = 2), **b** (non-member), and **f** (weekday) are false, ruling out other conditions.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., **e + f** or **a + b**) trigger different promotions? Not in this case, as **e + f** is false (f = Wednesday), and **a + b** is false.  
- The default ("No promotion") is only used if all three conditions are false.  

**Instance-Specific Guidance:**  
Prioritize conditions using **c** and **d** first. If met, apply "Double points". Otherwise, evaluate **e + f** or **a + b**.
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