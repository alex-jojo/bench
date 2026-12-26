

# Decision Procedure for Promotion Application

## **Ordered Conditions and Default**
Evaluate the following conditions in sequence. The first true condition determines the promotion. If none apply, use the default "No promotion".

---

### **Condition 1:**  
**`b AND c`** (Member and App Channel)  
→ **"Double points"**  
- Supported by: H01, H17, H20  
- Confirmed in scenarios where membership and app usage are both true, overriding other conditions.  

---

### **Condition 2:**  
**`d AND f`** (Subtotal ≥ CNY 200 and Weekend Order)  
→ **"CNY 20 off"**  
- Supported by: H08, H16  
- Confirmed when subtotal and weekend order are true, even if other facts (e.g., `b`, `c`) are false.  

---

### **Condition 3:**  
**`a AND d`** (First Order and Subtotal ≥ CNY 200)  
→ **"CNY 20 off"**  
- Supported by: H03  
- Confirmed in cases where first-time ordering and sufficient subtotal apply.  

---

### **Default:**  
If none of the above conditions are met:  
→ **"No promotion"**  

---

## **Instance-Specific Guidance**  
1. **Prioritize `b AND c`** first, as it directly triggers "Double points" and overrides other conditions (e.g., H01, H20).  
2. If `b AND c` is false, check **`d AND f`** next for "CNY 20 off" (H08, H16).  
3. If `d AND f` is false, check **`a AND d`** for "CNY 20 off" (H03).  
4. Avoid assuming "Free shipping" applies unless `e AND f` is explicitly true (not confirmed in any source).  

---

## **Unresolved Conflicts**  
- **Contradictory mappings for `d`**:  
  - Some sources (H16, H19) suggest `d` alone or with `f` triggers "CNY 20 off", while others (H19) imply `d` alone triggers "Double points".  
  - Resolution: The condition `d AND f` (Condition 2) is prioritized over `d` alone, aligning with H08 and H16.  

- **Role of `b AND d`**:  
  - H11/H12 suggest `b AND d` → "Double points", while H14 suggests `b AND d` → "CNY 20 off".  
  - Resolution: This conflict remains unresolved; future data will clarify whether `b AND d` maps to "Double points" or "CNY 20 off".  

---

## **Example Evaluation**  
**Scenario**:  
- `b = true`, `c = true`, `d = false`, `f = true`  
- **Condition 1** (`b AND c`) is **true** → **"Double points"** applied.  

**Scenario**:  
- `b = false`, `c = false`, `d = true`, `f = true`  
- **Condition 1** is false.  
- **Condition 2** (`d AND f`) is **true** → **"CNY 20 off"** applied.  

**Scenario**:  
- `a = true`, `d = true`, `f = false`  
- **Condition 1** is false.  
- **Condition 2** is false.  
- **Condition 3** (`a AND d`) is **true** → **"CNY 20 off"** applied.  

--- 

## **Key Takeaway**  
The conditions are ordered to prioritize membership and app usage first, followed by subtotal and weekend, then first-order status. Conflicts in `d` and `b AND d` mappings require further validation.