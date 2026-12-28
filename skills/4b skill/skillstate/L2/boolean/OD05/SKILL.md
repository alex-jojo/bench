

**Decision Policy:**

**Conditions (in order):**  
1. **(d ∧ e)** → **"CNY 20 off"**  
   (Merchandise subtotal ≥ CNY 200 **and** order includes a store-brand item)  

2. **f** → **"Free shipping"**  
   (Order placed on Saturday or Sunday)  

3. **(a ∨ b ∨ c)** → **"Double points"**  
   (First order, member, or placed via app)  

**Default:** **"No promotion"**  

---

**Explanation:**  
- **Fact Usage:** Each of the six facts (a–f) is used exactly once across the three conditions.  
  - Condition 1: **d** (subtotal ≥ CNY 200) and **e** (store-brand item).  
  - Condition 2: **f** (Saturday/Sunday).  
  - Condition 3: **a** (first order), **b** (member), **c** (app).  

- **Label Distribution:** Each allowed label is used once: "CNY 20 off", "Free shipping", "Double points", and "No promotion" as the default.  

- **Conflict Resolution:**  
  - Training data confirms that **(d ∧ e)** takes precedence over other conditions (e.g., OD05-005).  
  - **f** (Saturday/Sunday) overrides earlier conditions when applicable (e.g., OD05-006).  
  - **(a ∨ b ∨ c)** is only applied when no higher-priority conditions are met.  

- **Consistency with Training:**  
  - Correctly resolves conflicts in cross-feedback examples (e.g., "CNY 20 off" overrides "Double points" when (d ∧ e) is true).  
  - Aligns with OD05-005 (correct "CNY 20 off" for (d ∧ e)) and OD05-006 (correct "Double points" for (a ∨ b ∨ c) when no higher-priority conditions apply).  

This policy adheres to the public task structure, uses all facts once, and ensures labels are applied consistently with training evidence.