

### Skill for Promotion Assignment

**Rule:**  
For each order, apply promotions in this priority order:  

1. **Double points** if:  
   - The customer is a **Member** (b) **AND** the order includes a **store-brand item** (e).  

2. **CNY 20 off** if:  
   - The customer is a **Regular customer** (¬b) **AND** either:  
     - The **merchandise subtotal is ≥ CNY 200** (d), **OR**  
     - The order was placed on **Saturday/Sunday** (f) **AND** includes a **store-brand item** (e).  

3. **Free shipping** if:  
   - The customer is a **Regular customer** (¬b) **AND** the **merchandise subtotal is ≥ CNY 200** (d) **AND** the order was placed via the **App** (c).  

4. **No promotion** otherwise.  

---

### Key Observations & Supporting Examples:  

- **Members with store-brand items (e)** always get **Double points** (H01, H03, H04, H08, H10).  
- **Regular customers** with **d (≥200 CNY)** get **CNY 20 off** (H02, H05, H13, H16, H17).  
- **Regular customers** with **e (store-brand)** and **f (weekend)** also get **CNY 20 off** even if **d is false** (H02, H11).  
- **Regular customers** with **d (≥200 CNY)** and **c (App)** get **Free shipping** (H12).  
- **Unresolved ambiguity**: H18 (Regular, d true, e true, f true, website) contradicts the rule, as it should be **CNY 20 off** (due to d) but the correct answer might be **Free shipping** (no clear rule for website + d + e + f).  

---

### Unresolved Alternative:  
- **Free shipping** for **Regular customers** with **d (≥200 CNY)** and **f (weekend)** (e.g., H12 for App, but unclear for Website).  

This skill captures the most consistent patterns in the data.