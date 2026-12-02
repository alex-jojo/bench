

**Skill:**  
If the customer's first order (a) and the merchandise subtotal is at least CNY 200 (d) are both true, apply **"CNY 20 off"**. If not, check if the customer is a member (b) or the order includes a store-brand item (e). If either is true, apply **"Double points"**. If not, check if the order was placed via the app (c) or on a weekend (f). If either is true, apply **"Free shipping"**. If none of the conditions are met, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Priority Order:** Always evaluate conditions in sequence: `a AND d` → `b OR e` → `c OR f`.  
- **Fact Usage:** Each fact (a–f) is used exactly once across the three conditions.  
- **Conflicts:** If multiple conditions are true, the first valid condition (in order) determines the promotion.  

**Unresolved Alternative:**  
- The combination of `a AND c` (first order + app) could also trigger "Double points", but the first condition (`a AND d`) takes precedence.  
- If `d` is true but `a` is false, the second condition (`b OR e`) may override the default.  

**Markdown Skill for Future Cases:**  
```markdown  
If (a AND d) → "CNY 20 off"  
Else if (b OR e) → "Double points"  
Else if (c OR f) → "Free shipping"  
Else → "No promotion"  
```