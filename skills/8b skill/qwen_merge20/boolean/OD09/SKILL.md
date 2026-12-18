

**Skill:**  
Evaluate conditions in the following priority order:  
1. **a (first order)** → "Double points"  
2. **b (membership)** → "Double points"  
3. **c (app)** → "Double points"  
4. **d (subtotal ≥ CNY 200)** → "CNY 20 off"  
5. **e (store-brand item)** → "CNY 20 off"  
6. **f (Saturday/Sunday)** → "Free shipping"  
7. Default: "No promotion"  

**Instance-Specific Guidance:**  
- **Priority of Conditions:** The order above ensures "Double points" is triggered by first-time orders, membership, or app usage. Subtotal and store-brand items trigger "CNY 20 off", while weekends trigger "Free shipping".  
- **Conflicts:**  
  - **H19** (d true → "Double points") contradicts the "CNY 20 off" mapping for d. This may indicate an exception or a scenario where other conditions override d.  
  - **H03** (d and e true → "CNY 20 off") aligns with the d/e priority.  
- **Unresolved Alternatives:**  
  - If d is true and no higher-priority conditions (a/b/c) are met, "CNY 20 off" applies.  
  - If d is true and higher-priority conditions (a/b/c) are also met, the higher-priority condition takes precedence.  
  - "Free shipping" is only triggered if f is true and no higher-priority conditions are met.  

**Label Mapping:**  
- **Double points** for a, b, or c.  
- **CNY 20 off** for d or e.  
- **Free shipping** for f.  
- **No promotion** if all conditions are false.  

**Example Application:**  
- If a customer is a first-time member (a and b true), "Double points" applies.  
- If a customer uses the app (c true) and no higher-priority conditions, "Double points" applies.  
- If a customer has a subtotal ≥ CNY 200 (d true) and no higher-priority conditions, "CNY 20 off" applies.  
- If a customer orders on a weekend (f true) and no higher-priority conditions, "Free shipping" applies.