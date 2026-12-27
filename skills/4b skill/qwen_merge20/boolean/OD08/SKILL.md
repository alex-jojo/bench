

**Final Answer**
```markdown
**Skill:**  
If the order is placed via the app (c) or includes a store-brand item (e), apply **"CNY 20 off"**. If the merchandise subtotal is at least CNY 200 (d), apply **"CNY 20 off"**. If the order is placed on Saturday/Sunday (f), apply **"Free shipping"**. If the customer is a member (b) or has a first order (a), apply **"Double points"**. Otherwise, use **"No promotion"**.

**Instance-Specific Guidance:**  
- Evaluate conditions in order: **(a or b)** → **"Double points"**.  
- If false, check **(c or e)** → **"CNY 20 off"**.  
- If false, check **(d or f)** → **"Free shipping"**.  
- Default: **"No promotion"**.

**Label:** ["CNY 20 off"]
```