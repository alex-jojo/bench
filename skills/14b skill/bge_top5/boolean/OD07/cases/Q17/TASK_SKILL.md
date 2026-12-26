<trajectory_skill id="H08">


**Skill:**  
For orders placed on weekends (Saturday/Sunday) with a merchandise subtotal ≥ CNY 200 (`f AND d`), apply **"CNY 20 off"**. This overrides other promotions like "Double points" (which may require membership or first-time status, both false here). The presence of a store-brand item (`e`) and app placement (`c`) are unused in this case but are likely tied to other conditions.  

**Unresolved alternatives:**  
- The exact conditions for "Free shipping" or "Double points" remain ambiguous without further examples.  
- The role of `e` (store-brand item) and `c` (app) in other conditions is untested.  

**Instance-specific guidance:**  
Prioritize `f AND d` for "CNY 20 off" when applicable. Avoid assuming "Double points" applies without verifying membership (`b`) or first-time status (`a`).
</trajectory_skill>

<trajectory_skill id="H09">


**Provisional Skill for Instance H09:**

- **Observations:**  
  - When `b` (Membership: "Member") and `c` (Order via App) are both true, the promotion "CNY 20 off" applies.  
  - This is confirmed by trajectory H09, where these two facts were true, and the correct label was "CNY 20 off".  

- **Untested Possibilities:**  
  - Whether other combinations (e.g., `f` with `d` or `e`) could also trigger "CNY 20 off" or other promotions.  

- **Rule Out:**  
  - The promotion "Free shipping" or "Double points" is not triggered by `b` and `c` alone in this case.  

**Guidance for Future Cases:**  
If a customer is a member (`b`) and placed the order via the app (`c`), apply "CNY 20 off" unless a higher-priority condition is met.  

**Unresolved Alternatives:**  
Other conditions (e.g., involving `f` or `d`) may also apply depending on the order of evaluation.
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

<trajectory_skill id="H13">


**Provisional Skill:**  
If the customer is a **Member** (b) **and** the order was placed on a **Saturday/Sunday** (f), then a promotion applies (e.g., "Double points"). This overrides the default "No promotion" in such cases.  

**Observations from H13:**  
- **b (Member)** and **f (Saturday)** are true, but the submitted "No promotion" was incorrect.  
- **Unresolved alternatives:** The exact promotion (e.g., "Double points" vs. "CNY 20 off") depends on the condition's mapping, which is not fully specified here.  
- **Evidence rules out:** Conditions relying on false facts (e.g., app channel [c], subtotal ≥200 [d], store-brand item [e]).  

**Future Guidance:**  
Check for **b AND f** first. If true, apply the associated promotion (not "No promotion").
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the customer is a **Member** (b), placed the order via **App** (c), and has a **subtotal ≥ CNY 200** (d), then **"CNY 20 off"** applies. This is supported by trajectory H19, where all three facts (b, c, d) are true, and the incorrect submission of "No promotion" was ruled out. The order day (Saturday, f) and absence of store-brand items (e) are irrelevant here. Unresolved: Whether the promotion prioritizes "CNY 20 off" over "Free shipping" (if both conditions are met).  

**Instance-specific guidance:**  
Check for combinations of **b, c, d** to trigger **"CNY 20 off"**. Avoid assuming "No promotion" when **b, c, d** are true.
</trajectory_skill>