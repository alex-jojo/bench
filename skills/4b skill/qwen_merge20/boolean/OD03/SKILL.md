

**Skill:**  
If the customer's order is their first order (a = true), the promotion is **"Double points"**. If the order includes a store-brand item (e = true) and the subtotal is at least CNY 200 (d = true), the promotion is **"CNY 20 off"**. If the order is placed on Saturday or Sunday (f = true), the promotion is **"Free shipping"**. If none of these conditions are met, the default is **"No promotion"**.  

**Instance-Specific Guidance:**  
1. **Check a (first order)** first. If true, apply **"Double points"**.  
2. If a is false, check **d and e** (subtotal ≥ 200 and store-brand item). If true, apply **"CNY 20 off"**.  
3. If d and e are false, check **f** (Saturday/Sunday). If true, apply **"Free shipping"**.  
4. If none of the above, apply **"No promotion"**.  

**Unresolved Alternative:**  
If the first condition is not a but instead a combination like (e and f), "Double points" or "Free shipping" might apply. However, the current evidence confirms **a is true**, so **"Double points"** is the correct label.  

**Label:** "Double points"