

Based on the provided data, the promotion conditions are evaluated in the following order:

1. **Double points** if the customer is a **first-time order (a)** and a **member (b)**.  
2. **Free shipping** if the order is placed on **Saturday or Sunday (f)**.  
3. **CNY 20 off** if the subtotal is **≥ CNY 200 (d)** and the order includes a **store-brand item (e)**.  
4. **No promotion** if none of the above conditions are met.

### Key Observations:
- **Double points** apply only when the customer is a **first-time order** and a **member** (a and b).  
- **Free shipping** is triggered by **Saturday/Sunday orders (f)**, even if other conditions are not met.  
- **CNY 20 off** requires both a **subtotal ≥ CNY 200 (d)** and a **store-brand item (e)**.  
- **No promotion** is the default when none of the conditions are satisfied.  

### Unresolved Alternatives:
- The condition for **Free shipping** (f) may sometimes conflict with **Double points** (a and b), but the feedback indicates that **Free shipping** overrides **Double points** in cases where both conditions are met (e.g., H06).  
- The promotion **CNY 20 off** is only applicable when **d and e** are both true, but there are exceptions (e.g., H12) where the correct promotion is **CNY 20 off** despite d and e being false. This suggests a possible rule exception or additional hidden condition.  

### Skill for Future Cases:
```markdown
If the customer is a **first-time order (a)** and a **member (b)**, apply **Double points**.  
If the order is placed on **Saturday or Sunday (f)**, apply **Free shipping**.  
If the subtotal is **≥ CNY 200 (d)** and the order includes a **store-brand item (e)**, apply **CNY 20 off**.  
Otherwise, apply **No promotion**.
```