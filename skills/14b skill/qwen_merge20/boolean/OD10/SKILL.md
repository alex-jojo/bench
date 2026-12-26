

# Combined Decision Procedure for Promotion Application

## **Structured Conditions and Promotions**
Evaluate the three conditions in the specified order. If any condition is true, apply its associated promotion. If all are false, apply the default **"No promotion"**.

### **Condition 1**:  
**`(a AND b AND d)`** → **"Double points"**  
- *Triggered if the order is the customer's first (`a`), the customer is a Member (`b`), and the subtotal is ≥ CNY 200 (`d`).*  
- **Support**: H12, H13, H15.  
- **Conflict**: H11 (d alone triggers "Free shipping" in some cases, but this condition requires `a` and `b`).

---

### **Condition 2**:  
**`(c AND e)`** → **"CNY 20 off"**  
- *Triggered if the order is placed via the app (`c`) and includes a store-brand item (`e`).*  
- **Support**: H03, H16.  
- **Conflict**: H14 (same facts `d` and `e` trigger "Free shipping" in some cases, but this condition uses `c` instead of `d`).

---

### **Condition 3**:  
**`(f)`** → **"Free shipping"**  
- *Triggered if the order was placed on a weekend (`f`).*  
- **Support**: H05, H07.  
- **Conflict**: H11 (d alone triggered "Free shipping" in some cases, but this condition requires `f` alone).

---

## **Instance-Specific Guidance**
1. **Prioritize `a` (first order)**: If true, check for `b` (Member) and `d` (subtotal ≥ CNY 200) to trigger **"Double points"**.  
2. **Next, check `c` (app) and `e` (store-brand item)**: If both true, apply **"CNY 20 off"**.  
3. **Finally, evaluate `f` (weekend)**: If true, apply **"Free shipping"**.  
4. **Default to "No promotion"** if all conditions fail.

---

## **Unresolved Conflicts**
- **Condition 1 vs. H11**: If `d` is true but `a` or `b` is false, H11 suggests "Free shipping" might still apply, but this is untested.  
- **Condition 2 vs. H14**: `d` and `e` trigger "Free shipping" in some cases, but this condition uses `c` instead of `d`.  
- **Condition 3 vs. H11**: `d` alone may trigger "Free shipping" in some cases, but this condition requires `f`.  

---

## **Key Takeaways**
- **"Double points"** is strongly tied to `a` (first order).  
- **"CNY 20 off"** depends on `c` (app) and `e` (store-brand item).  
- **"Free shipping"** is triggered by `f` (weekend) but conflicts arise with `d` in untested scenarios.  
- **Default to "No promotion"** unless a condition explicitly matches the facts.