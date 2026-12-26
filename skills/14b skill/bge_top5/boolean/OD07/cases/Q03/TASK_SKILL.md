<trajectory_skill id="H01">


**Provisional Skill for Instance H01:**

If the customer is a first-time orderer (a), a Member (b), and placed the order via the App (c), then **"CNY 20 off"** applies.  
- **Supporting Trajectory ID:** H01  
- **Evidence:** All three facts (a, b, c) are true in this case, and the correct label was "CNY 20 off".  
- **Unresolved Alternatives:** Other conditions (e.g., involving fact d, e, or f) are untested here but could override this rule in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking the combination of a (first order), b (Member), and c (App) first. If all are true, apply "CNY 20 off". If not, evaluate other conditions in order.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
If the order is the customer's first (a), placed via the app (c), and has a merchandise subtotal ≥ CNY 200 (d), apply **"CNY 20 off"**.  

**Observations from H06:**  
- a (first order), c (app), and d (subtotal ≥ 200) are all true.  
- These facts align with the submitted label **"CNY 20 off"**, confirmed correct.  
- Other facts (e.g., e and f) are unused in this condition, per the task structure.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., e + f → "Free shipping") being valid in other cases.  
- The exact structure of the three conditions is inferred but not explicitly confirmed.  

**Future Guidance:**  
Prioritize checking for **a + c + d** first. If true, apply **"CNY 20 off"**. Otherwise, evaluate subsequent conditions.
</trajectory_skill>

<trajectory_skill id="H08">


**Skill:**  
For orders placed on weekends (Saturday/Sunday) with a merchandise subtotal ≥ CNY 200 (`f AND d`), apply **"CNY 20 off"**. This overrides other promotions like "Double points" (which may require membership or first-time status, both false here). The presence of a store-brand item (`e`) and app placement (`c`) are unused in this case but are likely tied to other conditions.  

**Unresolved alternatives:**  
- The exact conditions for "Free shipping" or "Double points" remain ambiguous without further examples.  
- The role of `e` (store-brand item) and `c` (app) in other conditions is untested.  

**Instance-specific guidance:**  
Prioritize `f AND d` for "CNY 20 off" when applicable. Avoid assuming "Double points" applies without verifying membership (`b`) or first-time status (`a`).
</trajectory_skill>

<trajectory_skill id="H10">


**Skill for Instance H10:**

- **Observations:**  
  - The order was placed on **Saturday** (fact **f** is true).  
  - The **merchandise subtotal** is **CNY 86** (fact **d** is false).  
  - The customer is a **Member** (fact **b** is true) but used the **Website** (fact **c** is false).  
  - No **store-brand items** (fact **e** is false).  

- **Condition Analysis:**  
  - **Condition 1** (e.g., `a AND e`): Fails because **e** is false.  
  - **Condition 2** (e.g., `b AND c AND d`): Fails because **c** and **d** are false.  
  - **Condition 3** (e.g., `f AND d`): Fails because **d** is false.  
  - **Default:** "No promotion" applies when all conditions fail.  

- **Conclusion:**  
  The submission of "Free shipping" was incorrect because the subtotal (**d**) did not meet the threshold. The correct promotion is **"No promotion"**.  

**Instance-Specific Guidance:**  
- When **f** is true (weekend order) but **d** is false (subtotal < CNY 200), and no other conditions apply, the default is **"No promotion"**.  
- **Unresolved Alternatives:** Other conditions (e.g., involving **b** or **a**) may apply in different scenarios but are not triggered here.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the customer is a **Member** (b), placed the order via **App** (c), and has a **subtotal ≥ CNY 200** (d), then **"CNY 20 off"** applies. This is supported by trajectory H19, where all three facts (b, c, d) are true, and the incorrect submission of "No promotion" was ruled out. The order day (Saturday, f) and absence of store-brand items (e) are irrelevant here. Unresolved: Whether the promotion prioritizes "CNY 20 off" over "Free shipping" (if both conditions are met).  

**Instance-specific guidance:**  
Check for combinations of **b, c, d** to trigger **"CNY 20 off"**. Avoid assuming "No promotion" when **b, c, d** are true.
</trajectory_skill>