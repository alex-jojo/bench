

### Skill for Promotion Selection

**Promotion Rules:**

1. **CNY 20 off** applies if the **merchandise subtotal is at least CNY 200 (d)**.  
2. **Free shipping** applies if the **order was placed on a weekend (f)** **and** via the **app (c)**.  
3. **Double points** applies if it is the **customer's first order (a)** **and** the customer is a **Member (b)**.  
4. **Default** is **No promotion** if none of the above conditions are met.

---

### Instance-Specific Guidance:

- **Check for d (subtotal ≥ 200) first**, as it directly maps to "CNY 20 off" and overrides other conditions (e.g., H01, H10).
- **If d is false**, check for **f (weekend)** and **c (app)** together for "Free shipping" (e.g., H02).
- **If neither d nor f+c applies**, check for **a (first order)** and **b (Member)** together for "Double points" (e.g., H06).
- **Otherwise, apply "No promotion"** (e.g., H08, where a and b are true but other conditions may conflict).

---

### Unresolved Alternatives:

- **H08** and **H12** show that "No promotion" can be correct even when a and b are true, suggesting potential exceptions or additional hidden rules (e.g., product brands or channel interactions).  
- **H09** and **H14** involve "Double points" with mixed conditions (e.g., a or b false), indicating possible edge cases or variations in rule application.  

Further data is needed to refine these edge cases.