

```markdown
## Merged Skill for Promotion Selection

### **Decision Procedure**
Evaluate the following conditions in this order. The first true condition determines the promotion. If all conditions are false, apply the default.

1. **If the customer is a member (b)** → **"CNY 20 off"**  
2. **If it is the customer's first order (a)** → **"Double points"**  
3. **If the order was placed via the app (c)** → **"CNY 20 off"**  
4. **If the subtotal is ≥ CNY 200 (d)** → **"Free shipping"**  
5. **If the order includes a store-brand item (e)** → **"Free shipping"**  
6. **If the order was placed on Saturday/Sunday (f)** → **"Free shipping"**  
7. **Default** → **"No promotion"**

---

### **Instance-Specific Guidance**
- **Priority of Conditions**:  
  - Membership status (`b`) is checked first, as it aligns with multiple sources (e.g., H15, H18) where "CNY 20 off" was confirmed.  
  - First-order status (`a`) is second, as it directly triggers "Double points" (H09).  
  - App placement (`c`) and store-brand items (`e`) are tied to "CNY 20 off" or "Free shipping" depending on context.  
  - Subtotal (`d`) and weekend orders (`f`) are prioritized for "Free shipping" (H03, H19).  

- **Unresolved Conflicts**:  
  - **H19** (a = true, e = true): The correct label was "Free shipping," but the rule would prioritize `a` (first order) → "Double points." This discrepancy suggests that the condition order may vary in edge cases.  
  - **Condition Overlap**: If multiple conditions are true (e.g., `b`, `c`, and `d`), the first evaluated condition determines the outcome.  

- **Key Assumptions**:  
  - The order of conditions is critical to resolve conflicts (e.g., `b` > `a` > `c` > `d`/`e`/`f`).  
  - "Double points" is only valid for first orders (`a`), while "CNY 20 off" applies to `b`, `c`, or combinations.  

---

### **Unresolved Alternatives**
1. **Condition Order Variability**: If `d` or `e` is prioritized over `c` or `b`, promotions like "Free shipping" may override "CNY 20 off" in some cases.  
2. **Membership vs. App Placement**: Conflicts arise when `b` and `c` are both true (e.g., H18). Feedback rules out "Double points" but confirms "CNY 20 off" as valid.  
3. **Default Applicability**: The default "No promotion" is only triggered if all conditions (`a`, `b`, `c`, `d`, `e`, `f`) are false, as seen in H13.  

---

### **Example Application**
- **Order**: `a = true`, `b = false`, `c = true`, `d = false`, `e = true`, `f = false`  
  - **Evaluation**:  
    1. `b` = false → skip  
    2. `a` = true → apply **"Double points"**  
  - **Result**: **"Double points"** (per H09)  

- **Order**: `b = true`, `a = true`, `c = false`, `d = false`, `e = false`, `f = false`  
  - **Evaluation**:  
    1. `b` = true → apply **"CNY 20 off"**  
  - **Result**: **"CNY 20 off"** (per H15)  

- **Order**: `e = true`, `a = false`, `b = false`, `c = false`, `d = true`, `f = false`  
  - **Evaluation**:  
    1. `b` = false → skip  
    2. `a` = false → skip  
    3. `c` = false → skip  
    4. `d` = true → apply **"Free shipping"**  
  - **Result**: **"Free shipping"** (per H03)  

```