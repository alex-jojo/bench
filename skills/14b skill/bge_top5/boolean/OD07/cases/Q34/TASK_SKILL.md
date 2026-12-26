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

<trajectory_skill id="H17">


**Provisional Skill for Instance H17**  
- **Observations**:  
  - The customer has no prior orders (a = true), but membership status is "Regular customer" (b = false), order was placed via Website (c = false), merchandise subtotal is CNY 86 (d = false), products are third-party (e = false), and order was on Wednesday (f = false).  
  - The submitted label "CNY 20 off" was correct, indicating the default promotion applies when all three conditions are false.  

- **Established Rule**:  
  If **none of the three conditions** (built from the six facts) are met, the **default promotion is "CNY 20 off"**.  

- **Unresolved Alternatives**:  
  - The exact definitions of the three conditions are unknown. For example, the conditions might involve combinations like (a AND b), (c AND d), (e OR f), but this is speculative.  
  - Other promotions (e.g., "Double points," "Free shipping") could apply under different condition configurations not tested here.  

- **Instance-Specific Guidance**:  
  Prioritize checking if any of the three conditions (likely involving a, b, c, d, e, f) are met. If all are false, default to "CNY 20 off."  

**Caveat**: This rule is provisional and based solely on H17. Further data is needed to confirm condition definitions.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the customer is a **Member** (b), placed the order via **App** (c), and has a **subtotal ≥ CNY 200** (d), then **"CNY 20 off"** applies. This is supported by trajectory H19, where all three facts (b, c, d) are true, and the incorrect submission of "No promotion" was ruled out. The order day (Saturday, f) and absence of store-brand items (e) are irrelevant here. Unresolved: Whether the promotion prioritizes "CNY 20 off" over "Free shipping" (if both conditions are met).  

**Instance-specific guidance:**  
Check for combinations of **b, c, d** to trigger **"CNY 20 off"**. Avoid assuming "No promotion" when **b, c, d** are true.
</trajectory_skill>