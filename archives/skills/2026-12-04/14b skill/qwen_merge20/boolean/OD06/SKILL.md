

# Decision Procedure for Promotion Application

**Ordered Conditions and Default:**
1. **If the customer is a Member (b) and placed the order via the app (c)** → Apply **"Double points"**.
2. **If the order includes a store-brand item (e) and was placed on a weekend (f)** → Apply **"Free shipping"**.
3. **If the merchandise subtotal is ≥ CNY 200 (d) and the order is the customer's first (a)** → Apply **"Free shipping"**.
4. **Default**: Apply **"No promotion"** if none of the above conditions are met.

---

### **Key Logic and Prioritization**
- **Condition 1** (b ∧ c) takes precedence over other conditions if met. This aligns with sources like H11, H13, and H18, which emphasize app-based member orders for "Double points".
- **Condition 2** (e ∧ f) and **Condition 3** (a ∧ d) both trigger "Free shipping" but are evaluated in sequence. If **Condition 2** is true, it overrides **Condition 3** (e.g., H16, H14).
- **Default** applies only when all three conditions are false (e.g., H09, H04).

---

### **Unresolved Conflicts and Guidance**
- **Conflict**: Sources like H01 (c ∧ e → "Free shipping") and H12 (d ∧ e → "Free shipping") suggest "Free shipping" can be triggered by store-brand items (e) alone, but this would require overlapping facts (e) in Conditions 2 and 3. To resolve, prioritize **Condition 2** (e ∧ f) over **Condition 3** (a ∧ d) if both are true.
- **Edge Case**: If **Condition 1** (b ∧ c) is false but **Condition 2** (e ∧ f) is true, apply "Free shipping" even if **Condition 3** (a ∧ d) is also true (as in H16).
- **Future Testing**: Validate if **Condition 3** (a ∧ d) should override **Condition 2** (e ∧ f) in scenarios where **a** and **d** are true but **f** is false (e.g., H17 vs. H03).

---

### **Instance-Specific Guidance**
- **Check Condition 1** (b ∧ c) first. If true, apply "Double points".
- **If Condition 1 is false**, check **Condition 2** (e ∧ f). If true, apply "Free shipping".
- **If Condition 2 is false**, check **Condition 3** (a ∧ d). If true, apply "Free shipping".
- **Otherwise**, apply the default "No promotion".

---

### **Example Walkthrough**
- **Case**: a = true, d = true, e = true, f = false, b = false, c = false  
  - Condition 1: b ∧ c = false  
  - Condition 2: e ∧ f = false  
  - Condition 3: a ∧ d = true → Apply "Free shipping".  
- **Case**: b = true, c = true, e = false, f = true  
  - Condition 1: b ∧ c = true → Apply "Double points" (overrides e ∧ f).  

---

### **Trajectory References**
- **H01, H02, H03, H12, H16, H17, H18, H19**: Support the prioritization of conditions and the use of facts.  
- **H09, H04, H08**: Confirm the default applies when all conditions are false.