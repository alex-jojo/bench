<trajectory_skill id="H09">


**Skill:**  
For this instance, the three conditions are:  
1. **a AND b** (first order and membership status is "Member")  
2. **c AND d** (app order and subtotal ≥ CNY 200)  
3. **e AND NOT f** (store-brand item and order not on weekend)  

**Observations:**  
- All three conditions are false in this case:  
  - Condition 1: a is true, but b is false (membership is "Regular customer").  
  - Condition 2: c is true, but d is false (subtotal is CNY 86).  
  - Condition 3: e is true, but f is true (order was on Saturday), making **NOT f** false.  

**Unresolved Alternatives:**  
- The exact grouping of facts into conditions is inferred from the outcome. Other groupings (e.g., using **f** in a different condition) might also explain the default, but the evidence rules out conditions that would trigger a promotion here.  

**Instance-Specific Guidance:**  
If an order is placed via the app (c), includes a store-brand item (e), and occurs on a weekend (f), but lacks a membership (b) and has a low subtotal (d), **no promotion** applies unless the conditions explicitly include **e AND NOT f** (which is false here).
</trajectory_skill>

<trajectory_skill id="H13">


**Skill for Instance H13**  
- **Observations**:  
  - Condition 1 (`a AND c`) is **true** (first order + app).  
  - Condition 2 (`d AND e`) is **false** (subtotal ≥200 is true, but store-brand item is false).  
  - Condition 3 (`b AND f`) is **false** (non-member + weekday).  
  - Default applies only if all conditions are false.  

- **Provisional Rule**:  
  If the customer is a first-time app user (`a AND c`), **Double points** is applied **before** considering other conditions.  

- **Unresolved Alternatives**:  
  - No evidence yet links `d` (subtotal ≥200) to "Free shipping" or "CNY 20 off" in this instance.  
  - The mapping of conditions to labels (e.g., `d AND e` → "Free shipping") remains untested here.  

- **Instance-Specific Guidance**:  
  Prioritize `a AND c` → **Double points** for first-time app orders. Avoid assuming `d` triggers "Free shipping" without confirming `e` (store-brand item).  

**Supporting Trajectory ID**: H13 (incorrect submission of "Free shipping" confirmed as invalid).
</trajectory_skill>

<trajectory_skill id="H14">


**Provisional Skill for Instance H14:**

- **Observations:**  
  - The order includes a store-brand item (`e = true`) and has a merchandise subtotal ≥ CNY 200 (`d = true`).  
  - These two facts together satisfy the first evaluated condition, which maps to **"Free shipping"**.  

- **Unresolved Alternatives:**  
  - The user incorrectly assumed "CNY 20 off" applied, likely due to the presence of `a = true` (first order) and `c = true` (app purchase). However, the first condition (combining `d` and `e`) takes precedence.  
  - The exact structure of the three conditions is not fully determined, but `d ∧ e` → "Free shipping" is strongly supported by this case.  

- **Instance-Specific Guidance:**  
  - Prioritize conditions involving `d` (subtotal ≥ 200) and `e` (store-brand item) when evaluating promotions.  
  - Avoid assuming "CNY 20 off" applies unless the first condition explicitly includes `a ∧ c` and no higher-priority condition is met.  

**Skill:**  
If an order includes a store-brand item **and** has a merchandise subtotal of at least CNY 200, apply **"Free shipping"** regardless of other facts. This combination (`d ∧ e`) takes precedence over other conditions.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for Instance H16**  
When an order includes a store-brand item **and** has a merchandise subtotal of at least CNY 200 (facts **d** and **e**), the promotion applied is **"CNY 20 off"**. This combination of facts (d AND e) triggers the first condition, overriding other possibilities.  

**Untested Alternatives**:  
- Whether other conditions (e.g., involving membership status or order day) might also apply if **d** and **e** were false.  
- Whether the order day (Saturday, fact **f**) interacts with other facts in untested conditions.  

**Supporting Trajectory ID**: H16 (correct submission confirms this rule).
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
In this instance, the three conditions are structured as:  
1. **(a AND b)** → false (prior orders exist, but membership is true)  
2. **(c AND d)** → false (ordered via app, but subtotal < CNY 200)  
3. **(e AND f)** → false (includes store-brand item, but not placed on weekend)  

All conditions are false, so the default **"No promotion"** applies.  

**Observations:**  
- The customer has prior orders (¬a), is a member (b), and ordered via app (c).  
- Subtotal < CNY 200 (¬d), includes a store-brand item (e), and ordered on a weekday (¬f).  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., which condition corresponds to "Double points" or "Free shipping") is not confirmed.  
- Other condition combinations (e.g., using OR instead of AND) could yield different results, but this trajectory supports the current setup.  

**Instance-Specific Guidance:**  
If all three conditions are false, default to **"No promotion"**. Verify that the conditions use all six facts exactly once.
</trajectory_skill>