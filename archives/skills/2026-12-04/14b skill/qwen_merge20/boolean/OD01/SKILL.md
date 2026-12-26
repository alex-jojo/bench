

# Skill for Future Cases: Promotion Determination

## **Decision Procedure**

Evaluate the following conditions in **order**. The **first true condition** determines the promotion. If all are false, apply the default.

---

### **1. Store-brand item + Weekend Order**  
**Condition:** `e AND f`  
**Promotion:** **"Free shipping"**  
- *Source support:* H01, H09, H12, H18  
- *Example:* If the order includes a store-brand item (e = true) and was placed on Saturday/Sunday (f = true), apply **"Free shipping"**.  

---

### **2. App + Subtotal ≥ CNY 200**  
**Condition:** `c AND d`  
**Promotion:** **"Free shipping"**  
- *Source support:* H03  
- *Example:* If the order was placed via the app (c = true) and the subtotal is ≥ CNY 200 (d = true), apply **"Free shipping"** (overrides other conditions).  

---

### **3. Membership + Subtotal ≥ CNY 200**  
**Condition:** `b AND d`  
**Promotion:** **"Double points"**  
- *Source support:* H04, H17  
- *Example:* If the customer is a Member (b = true) and the subtotal is ≥ CNY 200 (d = true), apply **"Double points"**.  

---

### **4. First Order + Store-brand Item**  
**Condition:** `a AND e`  
**Promotion:** **"Double points"**  
- *Source support:* H07  
- *Example:* If the customer has no prior orders (a = true) and includes a store-brand item (e = true), apply **"Double points"**.  

---

### **5. Membership + Weekend Order**  
**Condition:** `b AND f`  
**Promotion:** **"CNY 20 off"**  
- *Source support:* H15  
- *Example:* If the customer is a Member (b = true) and placed the order on a weekend (f = true), apply **"CNY 20 off"**.  

---

### **6. First Order + Membership**  
**Condition:** `a AND b`  
**Promotion:** **"CNY 20 off"**  
- *Source support:* H20  
- *Example:* If the customer has no prior orders (a = true) and is a Member (b = true), apply **"CNY 20 off"**.  

---

### **7. Subtotal ≥ CNY 200 (alone)**  
**Condition:** `d`  
**Promotion:** **"CNY 20 off"**  
- *Source support:* H05  
- *Example:* If the subtotal is ≥ CNY 200 (d = true), apply **"CNY 20 off"** (even if other conditions are false).  

---

### **Default (if all conditions false)**  
**Promotion:** **"No promotion"**  
- *Source support:* H06  

---

## **Key Notes**  
- **Conflict Resolution:**  
  - If `e AND f` or `c AND d` is true, **"Free shipping"** takes precedence over all other promotions.  
  - If `b AND d` is true, **"Double points"** overrides **"CNY 20 off"** (e.g., H04 vs H05).  
  - If `a AND b` or `b AND f` is true, **"CNY 20 off"** applies unless a higher-priority condition is met.  

- **Unresolved Alternatives:**  
  - The exact mapping of `e AND d`, `c AND f`, or `a AND f` to promotions is untested.  
  - The role of `a` (first order) in combination with `d` (subtotal) is unclear (H11 vs H20).  

- **Future Guidance:**  
  - Always evaluate conditions in the above order.  
  - If multiple conditions are true, the **first one in this list** determines the promotion.  
  - For ambiguous cases (e.g., `b AND d` vs `d` alone), prioritize **specific combinations** over standalone facts.  

--- 

**Cited Sources:** H01, H03, H04, H05, H07, H15, H17, H20, H06.