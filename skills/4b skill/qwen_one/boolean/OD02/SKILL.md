

The promotions are determined by the following conditions evaluated in order:

1. **Double points** if the customer is a **Member** and it's their **first order** (a=0 and b=Member).  
2. **CNY 20 off** if the merchandise subtotal is **at least CNY 200** (d ≥ 200).  
3. **Free shipping** if the order is placed on **Saturday or Sunday** (f=Saturday/Sunday).  
4. **No promotion** if none of the above apply.  

**Skill:**  
- **Double points** apply when the customer is a **Member** and it's their **first order**.  
- **CNY 20 off** applies when the subtotal is **≥ CNY 200**.  
- **Free shipping** applies when the order is placed on **Saturday or Sunday**.  
- **No promotion** is the default if none of the above conditions are met.  

**Unresolved Alternatives:**  
- The conditions for **Double points** (a=0 and b=Member) may conflict with **CNY 20 off** (d ≥ 200) in cases where both are true. The evaluation order ensures **CNY 20 off** takes precedence if d ≥ 200.  
- **Free shipping** (f=Saturday/Sunday) may conflict with **Double points** (a=0 and b=Member) if both are true. The evaluation order ensures **Free shipping** takes precedence if f is Saturday/Sunday.  

**Instance-Specific Guidance:**  
- Prioritize **CNY 20 off** for subtotals ≥ 200, regardless of other factors.  
- Check **Free shipping** for Saturday/Sunday orders, even if other conditions are met.  
- **Double points** apply only when the customer is a Member and it's their first order, not for other membership statuses.