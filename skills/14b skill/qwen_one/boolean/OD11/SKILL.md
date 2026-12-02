

### Skill: **Promotion Rule Based on Subtotal, Channel, and Membership**

**Rule:**  
- **Condition 1:** If the order subtotal is **≥ CNY 200** (`d`) **AND** the order was placed via **Website** (`c = false`), apply **"CNY 20 off"**.  
- **Condition 2:** If the customer is a **Member** (`b`) **AND** the order was placed via **App** (`c = true`), apply **"Double points"**.  
- **Condition 3:** If the order includes a **store-brand item** (`e`) **AND** was placed on **Saturday/Sunday** (`f`), apply **"Free shipping"**.  
- **Default:** Apply **"No promotion"**.

---

### Key Observations:
- **CNY 20 off** is frequently applied when `d` (subtotal ≥ 200) and `c = false` (Website), even if `e` (store-brand) is false (e.g., **H17**).  
- **Double points** seems tied to `b` (Member) and `c = true` (App), but **H01** (Member + App) was incorrectly labeled as "Double points", suggesting this rule may not hold universally.  
- **Free shipping** is rarely applied, and no clear pattern links it to `e` and `f`.  
- **No promotion** is the default, especially when `a` (first order) is true and `d` is false, or when `b` (Member) is false (e.g., **H03**, **H10**).  

---

### Unresolved Alternatives:
- **Condition 2** ("Double points") may be overridden by other rules (e.g., **H01**).  
- **Condition 3** ("Free shipping") lacks sufficient evidence to confirm its validity.  

**Cite:**  
- **H05**, **H17** (CNY 20 off with `d` and `c = false`).  
- **H03**, **H10** (No promotion with `a` true and `d` false).  
- **H04** (Double points attempted but incorrect).