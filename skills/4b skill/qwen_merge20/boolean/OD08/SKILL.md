

**Skill:**  
If the order includes a store-brand item (e) and this is the first true condition, apply **"Double points"**. If the order is placed on Saturday/Sunday (f), apply **"Free shipping"**. If the customer is a member (b) and the order is their first (a), apply **"Double points"**. Otherwise, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Check e (store-brand item)** first. If true, apply "Double points".  
- If e is false, check **f (Saturday/Sunday)**. If true, apply "Free shipping".  
- If f is false, check **a (first order) AND b (member)**. If true, apply "Double points".  
- If none of the above, apply **"No promotion"**.  

**Unresolved Alternative:**  
- The promotion could also be "CNY 20 off" if the subtotal (d) or app usage (c) is true, but these are not prioritized in the current conditions.  
- The conditions may vary in structure, but the feedback confirms "Double points" when e or a/b are true.  

**Label:** "Double points"